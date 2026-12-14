"""Draw assets/identity.svg: "build it, break it" beside a terminal replaying my tools' results, plus live GitHub numbers.

Run daily by the profile-refresh workflow.
"""
import json, os, sys, urllib.request

sys.path.insert(0, os.path.dirname(__file__))
import contrib

# Each line is a claim from the profile's evidence cards, shown as the command that proves it.
RUN = [("$", "capproof run --gateway naive", "#e6edf3"), (">", "BREACHED  spend went past the cap", "#f85149"),
       ("$", "capproof run --gateway strict", "#e6edf3"), (">", "HELD      cap held under concurrency", "#3fb950"),
       ("$", "mcpfuzz scan ./planted-server", "#e6edf3"), (">", "every planted bug flagged, fixed twin passes", "#3fb950"),
       ("$", "agentreplay diff v1 v2", "#e6edf3"), (">", "CHANGED   exit 1, CI fails the build", "#d29922"),
       ("$", "tokentax hi --vs en --tok gpt-4o", "#e6edf3"), (">", "4.76x -> 1.57x English token cost", "#58a6ff")]


def card(D, user):
    e = contrib.e
    W, H, T = 1200, 520, 16
    css = (f".s{{font-family:{contrib.SANS}}}.m{{font-family:{contrib.MONO}}}"
           f".ln{{opacity:0;animation:ln {T}s steps(1) infinite}}@keyframes ln{{0%{{opacity:0}}2%,88%{{opacity:1}}90%,100%{{opacity:0}}}}"
           ".cur{animation:bl 1s steps(2) infinite}@keyframes bl{50%{opacity:0}}"
           "@media (prefers-reduced-motion:reduce){.ln{opacity:1!important}}"
           ".led{animation:pulse 2s ease-in-out infinite}@keyframes pulse{50%{opacity:.3}}")
    o = ['<defs><pattern id="g" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#fff" stroke-opacity=".04"/></pattern></defs>',
         f'<rect width="{W}" height="{H}" rx="20" fill="#070b14"/><rect width="{W}" height="{H}" rx="20" fill="url(#g)"/>',
         f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="20" fill="none" stroke="#1f2a44"/>',
         '<text x="56" y="62" class="m" font-size="14" letter-spacing="4" fill="#8b949e">NAMAN-VERMA-02 / HOW I WORK</text>',
         '<text x="56" y="128" class="m" font-size="15" letter-spacing="4" fill="#58a6ff">MY RULE OF THUMB<tspan class="cur">_</tspan></text>']
    for i, (word, col) in enumerate((("BUILD IT.", "#e6edf3"), ("BREAK IT.", "#f85149"))):
        o.append(f'<text x="52" y="{210 + i * 84}" class="s" font-size="74" font-weight="800" letter-spacing="4" '
                 f'fill="none" stroke="{col}" stroke-width="2" stroke-dasharray="3 3">{word}</text>')
    langs = " / ".join(n for n, _, _ in D["top"][:3])
    o.append(f'<text x="56" y="350" class="m" font-size="18" font-weight="700" fill="#e6edf3">{e(langs)}</text>')
    o.append('<text x="56" y="378" class="m" font-size="14" fill="#8b949e">Results from each tool&#8217;s demo run, replayed →</text>')
    o.append(f'<line x1="56" y1="420" x2="{W - 56}" y2="420" stroke="#1f2a44"/>')
    stats = [("REPOSITORIES", user["public_repos"]), ("STARS", D["stars"]), ("CONTRIBUTIONS", D["total"]), ("FOLLOWERS", user["followers"])]
    for k, (lab, v) in enumerate(stats):
        x = 56 + k * 280
        o.append(f'<text x="{x}" y="448" class="m" font-size="12" letter-spacing="3" fill="#8b949e">{lab}</text>'
                 f'<text x="{x}" y="490" class="m" font-size="30" font-weight="700" fill="#e6edf3">{v:,}</text>')
    # terminal that replays the break tests line by line
    X, Y, TW, TH = 600, 34, 548, 374
    o.append(f'<rect x="{X}" y="{Y}" width="{TW}" height="{TH}" rx="12" fill="#0d1117" stroke="#30363d"/>'
             f'<path d="M{X} {Y + 12}a12 12 0 0 1 12-12h{TW - 24}a12 12 0 0 1 12 12v22h-{TW}z" fill="#161b22"/>'
             f'<circle cx="{X + 22}" cy="{Y + 17}" r="6" fill="#f85149"/><circle cx="{X + 42}" cy="{Y + 17}" r="6" fill="#d29922"/><circle cx="{X + 62}" cy="{Y + 17}" r="6" fill="#3fb950"/>'
             f'<text x="{X + TW / 2}" y="{Y + 22}" class="m" font-size="12" text-anchor="middle" fill="#8b949e">break-tests — zsh</text>'
             f'<circle class="led" cx="{X + TW - 22}" cy="{Y + 17}" r="4" fill="#3fb950"/>')
    for i, (p, txt, col) in enumerate(RUN):
        y = Y + 66 + i * 25 + (i // 2) * 6
        pc = "#3fb950" if p == "$" else "#6e7681"
        o.append(f'<text class="m ln" style="animation-delay:{i * .9:.1f}s" x="{X + 24}" y="{y}" font-size="15" xml:space="preserve">'
                 f'<tspan fill="{pc}">{p} </tspan><tspan fill="{col}">{e(txt)}</tspan></text>')
    o.append(f'<text x="{X + 24}" y="{Y + TH - 22}" class="m" font-size="15" fill="#3fb950">$ <tspan class="cur" fill="#e6edf3">▍</tspan></text>')
    label = (f"Naman Verma: build it, break it. A terminal replays results from my tools: capproof catches a naive gateway "
             f"(BREACHED) and passes a strict one (HELD); mcpfuzz flags every planted bug; agentreplay reports CHANGED; "
             f"tokentax shows Hindi dropping from 4.76x to 1.57x English tokens. {user['public_repos']} repositories, "
             f"{D['stars']} stars, {D['total']:,} contributions in the last year, {user['followers']} followers.")
    return contrib.svg(W, H, label, css, o)


if __name__ == "__main__":
    tok = os.environ["GITHUB_TOKEN"]
    req = urllib.request.Request(f"https://api.github.com/users/{contrib.USER}", headers={"Authorization": f"Bearer {tok}"})
    user = json.load(urllib.request.urlopen(req, timeout=30))
    open("assets/identity.svg", "w", encoding="utf-8", newline="\n").write(card(contrib.summarize(contrib.fetch(tok)), user))

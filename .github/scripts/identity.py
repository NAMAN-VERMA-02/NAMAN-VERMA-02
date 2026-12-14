"""Draw assets/identity.svg: an ASCII portrait of my avatar beside my name and live GitHub numbers.

`python identity.py portrait` turns the avatar into assets/portrait.txt once (needs Pillow, run locally).
`python identity.py` redraws the card from that text and today's GitHub data (run daily by the workflow).
"""
import io, json, os, sys, urllib.request

sys.path.insert(0, os.path.dirname(__file__))
import contrib

RAMP = " .:-=+*#%@"
N = 60  # portrait is N x N characters
TXT = "assets/portrait.txt"


def portrait():
    from PIL import Image, ImageOps
    raw = urllib.request.urlopen(f"https://avatars.githubusercontent.com/{contrib.USER}?s=240", timeout=30).read()
    im = ImageOps.autocontrast(Image.open(io.BytesIO(raw)).convert("L").resize((N, N)))
    rows = ["".join(RAMP[im.getpixel((x, y)) * (len(RAMP) - 1) // 255] for x in range(N)) for y in range(N)]
    open(TXT, "w", encoding="utf-8", newline="\n").write("\n".join(rows) + "\n")


def card(D, user, rows):
    e = contrib.e
    W, H, cx, cy, R = 1200, 520, 940, 215, 165
    css = (f".s{{font-family:{contrib.SANS}}}.m{{font-family:{contrib.MONO}}}"
           ".ring{transform-origin:940px 215px;animation:spin 40s linear infinite}@keyframes spin{to{transform:rotate(360deg)}}"
           ".ring2{transform-origin:940px 215px;animation:spin 60s linear infinite reverse}"
           ".scan{animation:scan 5s ease-in-out infinite}@keyframes scan{0%{transform:translateY(-200px);opacity:0}15%,85%{opacity:.5}100%{transform:translateY(200px);opacity:0}}"
           ".row{animation:fl 4s ease-in-out infinite alternate}@keyframes fl{from{opacity:.55}to{opacity:1}}"
           ".cur{animation:bl 1s steps(2) infinite}@keyframes bl{50%{opacity:0}}")
    o = ['<defs><pattern id="g" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#fff" stroke-opacity=".04"/></pattern>'
         f'<clipPath id="face"><circle cx="{cx}" cy="{cy}" r="{R - 14}"/></clipPath>'
         f'<radialGradient id="halo"><stop offset=".6" stop-color="#1f6feb" stop-opacity="0"/><stop offset="1" stop-color="#1f6feb" stop-opacity=".18"/></radialGradient></defs>',
         f'<rect width="{W}" height="{H}" rx="20" fill="#070b14"/><rect width="{W}" height="{H}" rx="20" fill="url(#g)"/>',
         f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="20" fill="none" stroke="#1f2a44"/>',
         '<text x="56" y="62" class="m" font-size="14" letter-spacing="4" fill="#8b949e">NAMAN-VERMA-02 / LIVING IDENTITY</text>',
         '<text x="56" y="128" class="m" font-size="15" letter-spacing="4" fill="#58a6ff">MY RULE OF THUMB<tspan class="cur">_</tspan></text>']
    for i, word in enumerate(("BUILD IT.", "BREAK IT.")):
        o.append(f'<text x="52" y="{210 + i * 84}" class="s" font-size="74" font-weight="800" letter-spacing="4" '
                 f'fill="none" stroke="{('#e6edf3', '#f85149')[i]}" stroke-width="2" stroke-dasharray="3 3">{word}</text>')
    langs = " / ".join(n for n, _, _ in D["top"][:3])
    o.append(f'<text x="56" y="350" class="m" font-size="18" font-weight="700" fill="#e6edf3">{e(langs)}</text>')
    o.append('<text x="56" y="378" class="m" font-size="14" fill="#8b949e">Backend · AI infrastructure · security testing</text>')
    o.append(f'<line x1="56" y1="420" x2="{W - 56}" y2="420" stroke="#1f2a44"/>')
    stats = [("REPOSITORIES", user["public_repos"]), ("STARS", D["stars"]), ("CONTRIBUTIONS", D["total"]), ("FOLLOWERS", user["followers"])]
    for k, (lab, v) in enumerate(stats):
        x = 56 + k * 280
        o.append(f'<text x="{x}" y="448" class="m" font-size="12" letter-spacing="3" fill="#8b949e">{lab}</text>'
                 f'<text x="{x}" y="490" class="m" font-size="30" font-weight="700" fill="#e6edf3">{v:,}</text>')
    # portrait: one text line per row of characters, clipped to a circle
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#halo)"/><g clip-path="url(#face)" class="m" font-size="7.4" fill="#c9d1d9">')
    step, top = 2 * (R - 14) / len(rows), cy - (R - 14)
    for i, r in enumerate(rows):
        o.append(f'<text class="row" style="animation-delay:{(i % 12) * .3:.1f}s" x="{cx - (R - 14)}" y="{top + (i + 1) * step:.1f}" '
                 f'textLength="{2 * (R - 14)}" lengthAdjust="spacingAndGlyphs" xml:space="preserve">{e(r)}</text>')
    o.append(f'<rect class="scan" x="{cx - R}" y="{cy - 2}" width="{2 * R}" height="4" fill="#58a6ff"/></g>')
    o.append(f'<circle class="ring" cx="{cx}" cy="{cy}" r="{R + 8}" fill="none" stroke="#8957e5" stroke-opacity=".6" stroke-width="2" stroke-dasharray="120 40 6 40"/>')
    o.append(f'<circle class="ring2" cx="{cx}" cy="{cy}" r="{R + 22}" fill="none" stroke="#58a6ff" stroke-opacity=".35" stroke-dasharray="2 10"/>')
    label = (f"Naman Verma: ASCII portrait with {user['public_repos']} repositories, {D['stars']} stars, "
             f"{D['total']:,} contributions in the last year, {user['followers']} followers.")
    return contrib.svg(W, H, label, css, o)


if __name__ == "__main__":
    if sys.argv[1:] == ["portrait"]:
        portrait()
    else:
        tok = os.environ["GITHUB_TOKEN"]
        req = urllib.request.Request(f"https://api.github.com/users/{contrib.USER}", headers={"Authorization": f"Bearer {tok}"})
        user = json.load(urllib.request.urlopen(req, timeout=30))
        rows = open(TXT, encoding="utf-8").read().splitlines()
        assert len(rows) == N, "portrait.txt is missing or the wrong size; run: python identity.py portrait"
        open("assets/identity.svg", "w", encoding="utf-8", newline="\n").write(card(contrib.summarize(contrib.fetch(tok)), user, rows))

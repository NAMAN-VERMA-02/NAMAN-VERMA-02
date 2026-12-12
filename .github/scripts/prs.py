"""Rebuild my pull requests to other people's repos: the README list between PRS markers and assets/oss.svg."""
import html, json, os, re, sys, urllib.request

sys.path.insert(0, os.path.dirname(__file__))
from theme import light

USER = "NAMAN-VERMA-02"
SANS = "'Segoe UI',Inter,-apple-system,'Helvetica Neue',Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"


def api(url):
    token = os.environ.get("GITHUB_TOKEN")
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json",
                                               **({"Authorization": f"Bearer {token}"} if token else {})})
    return json.load(urllib.request.urlopen(req, timeout=30))


def classify(state, merged_by, user=USER):
    """'merged' only when someone else merged it; closed-unmerged and self-merged PRs are left out."""
    if state == "open":
        return "open"
    if merged_by and merged_by != user:
        return "merged"
    return None


def clean_title(title):
    t = re.sub(r"^\w+(\([^)]*\))?!?:\s*", "", title.strip())  # drop "fix(scope): " style prefixes
    return t[:1].upper() + t[1:]


def row(pr):
    return (f"- **[{pr['repo']}](https://github.com/{pr['repo']})** [#{pr['number']}]({pr['url']}) "
            f"{clean_title(pr['title']).replace('<', '&lt;')} <sub>· {pr['note']}</sub>")


def render_svg(merged, open_, show_open=5):
    """GitHub-style card: one row per PR, merged first, then the newest open ones. Each PR is a dict with repo, number, title, note."""
    e = html.escape
    rows = [("MERGED BY THE PROJECT'S MAINTAINERS", "#a371f7", merged), ("WAITING FOR REVIEW", "#3fb950", open_[:show_open])]
    hidden = len(open_) - len(rows[1][2])
    h = 150 + sum(60 + 92 * len(prs) for _, _, prs in rows if prs) + 20 + (56 if hidden else 0)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 {h}" width="1440" height="{h}" role="img" '
         f'aria-label="Pull requests to other projects: {len(merged)} merged by maintainers, {len(open_)} waiting for review">',
         '<style>.r{opacity:0;animation:in .5s ease-out forwards}@keyframes in{from{opacity:0;transform:translateX(-14px)}'
         'to{opacity:1;transform:none}}@media (prefers-reduced-motion:reduce){.r{animation:none;opacity:1}}</style>',
         f'<rect x="1" y="1" width="1438" height="{h - 2}" rx="22" fill="#0d1117" stroke="#30363d" stroke-width="2"/>',
         f'<text x="56" y="78" font-family="{MONO}" font-size="26" font-weight="700" fill="#8b949e" letter-spacing="5">'
         'OPEN SOURCE</text>',
         f'<text x="1384" y="84" font-family="{SANS}" font-size="44" font-weight="800" text-anchor="end">'
         f'<tspan fill="#a371f7">{len(merged)} merged</tspan><tspan fill="#484f58">  ·  </tspan>'
         f'<tspan fill="#3fb950">{len(open_)} in review</tspan></text>',
         '<line x1="56" y1="116" x2="1384" y2="116" stroke="#30363d" stroke-width="2"/>']
    y, n = 150, 0
    for label, color, prs in rows:
        if not prs:
            continue
        o.append(f'<text x="56" y="{y + 26}" font-family="{MONO}" font-size="22" font-weight="700" fill="{color}" '
                 f'letter-spacing="3">{label}</text>')
        y += 60
        for pr in prs:
            icon = (f'<circle cx="80" cy="{y + 28}" r="22" fill="{color}"/><path d="M70 {y + 28}l7 7 14-15" fill="none" '
                    f'stroke="#0d1117" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
                    if color == "#a371f7" else
                    f'<circle cx="80" cy="{y + 28}" r="20" fill="none" stroke="{color}" stroke-width="5"/>'
                    f'<circle cx="80" cy="{y + 28}" r="7" fill="{color}"/>')
            title = clean_title(pr["title"])
            title = title if len(title) <= 92 else title[:89] + "..."
            o.append(f'<g class="r" style="animation-delay:{.15 + n * .12:.2f}s">{icon}'
                     f'<text x="124" y="{y + 26}" font-family="{SANS}" font-size="30" font-weight="700" fill="#e6edf3">'
                     f'{e(pr["repo"])} <tspan fill="#8b949e" font-weight="400">#{pr["number"]}</tspan></text>'
                     f'<text x="124" y="{y + 64}" font-family="{SANS}" font-size="24" fill="#8b949e">{e(title)}</text>'
                     f'<text x="1384" y="{y + 26}" font-family="{MONO}" font-size="22" fill="{color}" text-anchor="end">'
                     f'{e(pr["note"])}</text></g>')
            y, n = y + 92, n + 1
    if hidden:
        o.append(f'<text x="124" y="{y + 30}" font-family="{SANS}" font-size="24" fill="#8b949e">+ {hidden} more waiting for review '
                 '· every link is in the list below</text>')
    return "".join(o) + "</svg>\n"


def main():
    items = api(f"https://api.github.com/search/issues?q=author:{USER}+is:pr+-user:{USER}&per_page=100")["items"]
    assert items, "GitHub returned no PRs; refusing to blank the section"
    merged, open_ = [], []
    for it in items:
        pr = api(it["pull_request"]["url"])
        info = {"repo": it["repository_url"].split("/repos/", 1)[1], "number": pr["number"],
                "url": pr["html_url"], "title": it["title"]}
        kind = classify(it["state"], (pr.get("merged_by") or {}).get("login"))
        if kind == "merged":
            merged.append({**info, "when": pr["merged_at"], "note": f"merged {pr['merged_at'][:10]}"})
        elif kind == "open":
            open_.append({**info, "when": pr["created_at"], "note": f"opened {pr['created_at'][:10]}"})
    merged.sort(key=lambda p: p["when"], reverse=True)
    open_.sort(key=lambda p: p["when"], reverse=True)
    parts = []
    if merged:
        parts += ["**Merged by the project's maintainers**", ""] + [row(p) for p in merged] + [""]
    if open_:
        parts += ["**Waiting for review**", ""] + [row(p) for p in open_] + [""]
    block = "<!--PRS:START-->\n" + "\n".join(parts) + "<!--PRS:END-->"
    text = open("README.md", encoding="utf-8").read()
    new, n = re.subn(r"<!--PRS:START-->.*?<!--PRS:END-->", lambda _: block, text, flags=re.S)
    assert n == 1, "PRS markers not found exactly once"
    open("README.md", "w", encoding="utf-8", newline="\n").write(new)
    card = render_svg(merged, open_)
    open("assets/oss.svg", "w", encoding="utf-8", newline="\n").write(card)
    open("assets/oss-light.svg", "w", encoding="utf-8", newline="\n").write(light(card))
    print(f"{len(merged)} merged, {len(open_)} open")


if __name__ == "__main__":
    main()

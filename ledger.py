"""Draws assets/ledger.svg and ledger-light.svg: pull requests merged upstream, as cuts.
Run: GITHUB_TOKEN=... python ledger.py   (standard library only; the workflow runs it daily)"""
import json, os, pathlib, urllib.request

ME = "NAMAN-VERMA-02"
REPOS = ["vprusso/toqito", "theochem/AtomDB", "chunkhound/chunkhound", "python/typeshed", "docling-project/docling", "theochem/PyCI"]
# ground, text, strong text, red
DARK = ("#0b0a0a", "#b8aca8", "#e8d8d3", "#d32227")
LIGHT = ("#c6c6cc", "#3a3638", "#171415", "#b4191d")


def fetch():
    parts = " ".join(f'r{i}: search(type: ISSUE, query: "repo:{r} is:pr is:merged author:{ME}") {{ issueCount }}' for i, r in enumerate(REPOS))
    req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": f"{{ {parts} }}"}).encode(),
                                 {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": "profile-ledger"})
    reply = json.load(urllib.request.urlopen(req, timeout=30))
    if reply.get("errors"):
        raise SystemExit(reply["errors"])  # keep the last good drawing
    return {r: reply["data"][f"r{i}"]["issueCount"] for i, r in enumerate(REPOS)}


def cuts(n, x, y):
    """Tally marks: four strokes, then one across them. Each draws itself in turn."""
    out = ""
    for i in range(n):
        gx, late = x + (i // 5) * 62, f'style="animation-delay:{i * .12:.2f}s"'
        out += (f'<path {late} d="M{gx + i%5*11 + 5} {y-15}l3 14-6 17-1-15z"/>' if i % 5 < 4 else
                f'<path {late} d="M{gx-6} {y+9}l26-10 28-9-24 13z"/>')
    return out


def draw(merged, theme):
    ink, text, strong, red = theme
    rows = sorted(merged.items(), key=lambda kv: -kv[1])
    half, body = (len(rows) + 1) // 2, ""
    for i, (repo, n) in enumerate(rows):
        x, y = (52, 122 + i * 50) if i < half else (640, 122 + (i - half) * 50)
        body += f'<text x="{x}" y="{y+6}" fill="{text}" font-size="19">{repo.split("/")[1]}</text><text x="{x+156}" y="{y+6}" fill="{strong}" font-size="19" font-weight="700" text-anchor="end">{n}</text><g class="c" fill="{red}">{cuts(n, x + 182, y)}</g>'
    h, total = 122 + half * 50 + 14, sum(merged.values())
    label = f"{total} pull requests merged upstream: " + ", ".join(f"{r} {n}" for r, n in rows)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 {h}" role="img" aria-label="{label}"><title>{label}</title>
<style>text{{font-family:Consolas,ui-monospace,SFMono-Regular,Menlo,monospace}}.c path{{animation:c 9s infinite backwards}}@keyframes c{{0%{{opacity:0;transform:translate(8px,-14px)}}3%,94%{{opacity:1;transform:none}}100%{{opacity:0}}}}@media(prefers-reduced-motion:reduce){{.c path{{animation:none}}}}</style>
<rect width="1000" height="{h}" fill="{ink}"/><path d="M52 56h34" stroke="{red}" stroke-width="3"/><text x="102" y="63" fill="{text}" font-size="19" letter-spacing="2">{total} MERGED UPSTREAM</text>{body}</svg>'''


if __name__ == "__main__":
    assert cuts(5, 0, 0).count("<path") == 5 and cuts(0, 0, 0) == ""
    data = fetch()
    for name, theme in (("ledger", DARK), ("ledger-light", LIGHT)):
        pathlib.Path(__file__).parent.joinpath("assets", name + ".svg").write_text(draw(data, theme), encoding="utf-8")

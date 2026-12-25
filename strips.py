"""Draws the small animations around each README image: a status line above, a pixel scene below.
Run: python strips.py   (standard library only)"""
import pathlib

OUT = pathlib.Path(__file__).parent / "assets"
# cat, its stripes, red, quiet line, text, bright text
DARK = ("#b8aca8", "#4a4443", "#e0272c", "#3a3535", "#8f8581", "#f2e9e6")
LIGHT = ("#1e1a1b", "#77717a", "#b4191d", "#c4c4cb", "#6a646b", "#b4191d")

STATUS = {  # working line, then the line it ends on
    "room": ("Keeping watch", "All quiet."), "portrait": ("Drawing the blade", "Ready."),
    "play": ("Tuning the strings", "Press play, then unmute."), "wirecheck": ("Reading the whole repo", "Found one."),
    "capproof": ("Pushing the budget", "Cap broken."), "mcpfuzz": ("Throwing blades", "Direct hit."),
    "agentreplay": ("Rewinding the tape", "Caught a different move."), "ledger": ("Counting the cuts", "Still counting."),
}

BODY = ["............X.X.", "X...........XXX.", "X..........XXXXX", "X..........XXoXX", ".X.XXsXXsXXXXXXX", ".XXXXsXXsXXXXXX.", "..XXXsXXsXXXX...", "..XXXXXXXXXXX..."]
STEP1 = BODY + ["..XX.XX..XX.XX..", "..X...X..X...X.."]
STEP2 = BODY + ["...XXX....XXX...", "...X.X....X.X..."]
NAP = ["................", "................", "................", "...X.X..........", "...XXXXXsXXsX...", "..XXXXXXsXXsXXX.", "..XssXXXXXXXXXXX", "..XXXXXXXXXXXXXX", "...XXXXXXXXXXXXX", "....XXXXXXXXXXX."]


def sprite(rows, c, cls="", px=3):
    """Pixel art; a run of equal pixels becomes one rect."""
    out, ink = "", {"X": c[0], "s": c[1], "o": c[2]}
    for y, row in enumerate(rows):
        x = 0
        while x < len(row):
            n = x
            while n < len(row) and row[n] == row[x]:
                n += 1
            if row[x] in ink:
                out += f'<path fill="{ink[row[x]]}" d="M{x*px} {y*px}h{(n-x)*px}v{px}h-{(n-x)*px}z"/>'
            x = n
    return f'<g class="{cls}">{out}</g>'


def svg(w, h, css, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" shape-rendering="crispEdges" role="img" aria-label="{label}"><style>'
            f'{css}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}.b,.end{{display:none}}}}</style>{body}</svg>')


def status(work, done, c, late):
    """A turning blade, a gleam running through the words, then the result."""
    css = ('text{font:15px Consolas,ui-monospace,SFMono-Regular,Menlo,monospace}.t{animation:t 1.2s steps(8) infinite;transform-origin:14px 15px}@keyframes t{to{transform:rotate(360deg)}}'
           '.g{animation:g 2s linear infinite}@keyframes g{from{transform:translateX(-90px)}to{transform:translateX(330px)}}'
           '.work{animation:w 9s step-end infinite}.end{animation:e 9s step-end infinite}@keyframes w{0%{opacity:1}72%,100%{opacity:0}}@keyframes e{0%{opacity:0}72%,100%{opacity:1}}'
           f'.work,.end{{animation-delay:-{late:.1f}s}}'
           '.d{animation:d 1.2s step-end infinite}.d2{animation-name:d2}.d3{animation-name:d3}@keyframes d{0%{opacity:1}}@keyframes d2{0%{opacity:0}33%{opacity:1}}@keyframes d3{0%{opacity:0}66%{opacity:1}}')
    x = 34 + len(work) * 8.25
    blade = f'<path shape-rendering="geometricPrecision" d="M14 4l3 8 8 3-8 3-3 8-3-8-8-3 8-3z" fill="{c[2]}"/>'
    words = f'<text x="34" y="20" textLength="{len(work)*8.25:.0f}"'
    return svg(420, 30, css, f'''<defs><linearGradient id="s"><stop stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><mask id="m"><rect class="g" width="80" height="30" fill="url(#s)"/></mask></defs>
<g class="work"><g class="t">{blade}</g>{words} fill="{c[4]}">{work}</text><g mask="url(#m)">{words} fill="{c[5]}">{work}</text></g>{"".join(f'<rect class="d d{i+1}" x="{x + 5 + i*7:.0f}" y="17" width="3" height="3" fill="{c[4]}"/>' for i in range(3))}</g>
<g class="end"><path d="M7 15l5 5 9-11" fill="none" stroke="{c[2]}" stroke-width="3" shape-rendering="geometricPrecision"/><text x="34" y="20" fill="{c[0]}">{done}</text></g>''', f"{work}. {done}")


WALK = '.a{animation:a .5s step-end infinite}.b{animation:b .5s step-end infinite}@keyframes a{0%{opacity:1}50%{opacity:0}}@keyframes b{0%{opacity:0}50%{opacity:1}}'


def scenes(c):
    """name: (css, body, label). The ground is at y=38 in a 846x44 strip."""
    walker = sprite(STEP1, c, "a") + sprite(STEP2, c, "b")
    place = lambda cls, inner, y=8: f'<g class="{cls}"><g transform="translate(0 {y})">{inner}</g></g>'
    paws = "".join(f'<path class="p" style="animation-delay:{i*.6:.1f}s" fill="{c[1]}" d="M{40+i*42} 34h6v3h-6zM{39+i*42} 31h2v2h-2zM{42+i*42} 30h2v2h-2zM{45+i*42} 31h2v2h-2z"/>' for i in range(19))
    petals = "".join(f'<path class="f" style="animation-delay:-{i*1.37%9:.2f}s;animation-duration:{7+i%4}s" fill="{c[2] if i%3 else c[0]}" d="M0 {6+i*11%28}h6v3h-3v3h-3z"/>' for i in range(14))
    notes = "".join(f'<path class="n" style="animation-delay:-{i*.35:.2f}s" fill="{c[2] if i%4==1 else c[0]}" d="M{30+i*56} 12h{12 if i%2 else 3}v3h-{9 if i%2 else 0}v14h-9v-6h6z"/>' for i in range(15))
    coin = f'<path shape-rendering="geometricPrecision" fill="{c[2]}" d="M59 14a8 8 0 1 0 .1 0z"/><path fill="#fff" d="M58 18h2v8h-2z"/>'
    knife = lambda y, k: f'<g class="k" style="animation-delay:-{k}s"><path shape-rendering="geometricPrecision" fill="{c[0] if k else c[2]}" d="M0 {y}h22l14 3-14 3h-22z"/><path fill="{c[1]}" d="M-26 {y+2}h20v2h-20z"/></g>'
    zs = "".join(f'<path class="z" style="animation-delay:{i}s" fill="none" stroke="{c[0]}" stroke-width="2" d="M{470+i*13} {20-i*5}h7l-7 7h7"/>' for i in range(3))
    spark = "".join(f'<path class="h" fill="{c[2]}" d="M{800+x} {y}h4v4h-4z"/>' for x, y in [(0, 4), (12, 12), (4, 20), (16, 26), (-8, 28)])
    across = "@keyframes x{from{transform:translateX(-60px)}to{transform:translateX(860px)}}"
    return {
        "room": (WALK + across + ".x{animation:x 13s linear infinite}.p{opacity:0;animation:p 13s linear infinite}@keyframes p{0%,5%{opacity:0}8%{opacity:1}24%,100%{opacity:0}}", paws + place("x", walker), "A pixel cat walks past and leaves paw prints"),
        "portrait": (".f{animation:f 8s linear infinite}@keyframes f{0%{transform:translate(860px,-6px)}25%{transform:translate(630px,5px)}50%{transform:translate(410px,-5px)}75%{transform:translate(190px,6px)}100%{transform:translate(-20px,-4px)}}", petals, "Petals blow past on the wind"),
        "play": (".n{animation:n 1.4s ease-in-out infinite alternate}@keyframes n{from{transform:translateY(5px)}to{transform:translateY(-7px)}}", notes, "A row of notes bounces"),
        "wirecheck": (WALK + ".x{animation:x 11s linear infinite}.u{animation:u 11s linear infinite}@keyframes x{0%{transform:translateX(-60px)}70%{transform:translateX(560px)}76%{transform:translate(610px,-10px)}80%,92%{transform:translateX(650px)}100%{transform:translateX(860px)}}@keyframes u{0%{transform:translateX(60px)}78%{transform:translateX(690px)}79%,100%{transform:translateX(690px) scale(0)}}", f'<g class="u"><path fill="{c[2]}" d="M3 29h9v6H3zM0 27h3v2H0zM12 27h3v2h-3zM0 35h3v3H0zM12 35h3v3h-3zM6 26h3v3H6z"/></g>' + place("x", walker), "A pixel cat hunts a red bug and catches it"),
        "capproof": (WALK + ".x{animation:x 12s linear infinite}.o{animation:o 12s linear infinite}@keyframes x{0%{transform:translateX(-80px)}84%{transform:translateX(730px)}92%,100%{transform:translateX(730px)}}@keyframes o{0%{transform:translateX(-80px)}84%{transform:translateX(730px)}94%,100%{transform:translate(770px,60px)}}", place("x", walker) + f'<g class="o">{coin}</g>', "A pixel cat pushes a coin off the edge"),
        "mcpfuzz": (".k{animation:k 2.4s linear infinite}@keyframes k{from{transform:translateX(-40px)}to{transform:translateX(770px)}}.h{animation:h .8s step-end infinite}@keyframes h{0%{opacity:1}25%{opacity:0}}", knife(6, 0) + knife(16, .8) + knife(26, 1.6) + spark, "Small blades fly across and strike sparks"),
        "agentreplay": (WALK + ".x{animation:x 10s linear infinite alternate}@keyframes x{from{transform:translateX(40px)}to{transform:translateX(740px)}}", place("x", walker), "A pixel cat walks forward, then the tape rewinds it"),
        "ledger": (".z{opacity:0;animation:z 3s linear infinite}@keyframes z{0%{opacity:0}30%{opacity:1}100%{opacity:0;transform:translate(8px,-6px)}}.r{animation:r 3s ease-in-out infinite;transform-origin:0 38px}@keyframes r{50%{transform:scaleY(1.05)}}", f'<g class="r"><g transform="translate(420 8)">{sprite(NAP, c)}</g></g>{zs}', "The pixel cat falls asleep"),
    }


for theme, end in ((DARK, ""), (LIGHT, "-light")):
    for i, (name, (work, done)) in enumerate(STATUS.items()):  # staggered, so the lines do not all finish together
        (OUT / f"top-{name}{end}.svg").write_text(status(work, done, theme, i * 3.7 % 9), encoding="utf-8")
    for name, (css, body, label) in scenes(theme).items():
        edge = 790 if name == "capproof" else 846  # the coin needs an edge to fall off
        ground = "" if name in ("portrait", "play") else f'<path fill="{theme[3]}" d="M0 38h{edge}v2H0z"/>'
        (OUT / f"end-{name}{end}.svg").write_text(svg(846, 44, css, ground + body, label), encoding="utf-8")
assert all(len(set(map(len, s))) == 1 for s in (STEP1, STEP2, NAP)), "every sprite row must be the same width"

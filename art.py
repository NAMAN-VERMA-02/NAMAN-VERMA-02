"""Draws the README loops in assets/: an ink night room, one wide scene per project, and the portrait set in motion.
Run: python art.py for the dark set, python art.py light for the light one. Add draft for one frame, or portrait to redraw only that. Needs Chrome, ffmpeg, Pillow, numpy, OpenCV."""
import functools, math, pathlib, subprocess, sys, tempfile
import cv2
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
HERE = pathlib.Path(__file__).parent
OUT = HERE / "assets"
STILL = 14  # the frame people see with reduced motion
N, MS = 60, 100  # one 6 second loop; every motion below ends where it starts
LIGHT = "light" in sys.argv
RED = "#b4191d"
# ground, raised surface, quiet line, main line, deep red, screen, window pane, big type, halo
INK, COAL, ASH, BONE, BLOOD, SCREEN, PANE, TYPE, HALO = (
    ("#c6c6cc", "#b3b3bb", "#87858d", "#1e1a1b", "#7d1519", "#d9d9dd", "#d2d2d8", "#171415", "#d58c90") if LIGHT else
    ("#0b0a0a", "#1b1818", "#4a4443", "#b8aca8", "#5c1115", "#161313", "#120f0f", "#d8cecb", "#7a1216"))
SOURCE = HERE / ("portrait-source-light.webp" if LIGHT else "portrait-source.webp")


def shoot(html, w, h, tmp, name):
    page = pathlib.Path(tmp, name + ".html")
    page.write_text(f'<body style="margin:0;background:{INK}">{html}</body>', encoding="utf-8")
    png = page.with_suffix(".png")
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={tmp}/{name}",
                    f"--window-size={w},{h + 120}", f"--screenshot={png}", page.as_uri()], check=True, capture_output=True, timeout=90)
    return Image.open(png).convert("RGB").crop((0, 0, w, h))


def noise(w, h, cells, rng):
    """Smooth noise, 0 to 1, from a few sizes of random grid."""
    out = sum(np.asarray(Image.fromarray(rng.random((max(2, h // c), max(2, w // c))).astype("float32")).resize((w, h), Image.BICUBIC)) * a
              for c, a in cells)
    return (out - out.min()) / (out.max() - out.min())


def moon(path, r=190):
    """A worn red disc: scratched harder towards the rim."""
    rng, d = np.random.default_rng(3), 2 * r
    y, x = np.mgrid[-r:r, -r:r] / r
    dist = np.hypot(x, y)
    worn = noise(d, d, [(60, 1), (22, .7), (8, .5), (3, .35)], rng)
    dark = np.clip((worn - (.72 - .22 * dist ** 3)) * 9, 0, 1) * .85
    rgb = np.array([180, 25, 29]) * (1 if LIGHT else 1 - dark[..., None]) * (.86 + .28 * noise(d, d, [(4, 1), (2, 1)], rng)[..., None])
    alpha = np.clip((1 - dist) * r, 0, 1) * (1 - dark if LIGHT else 1) * 255  # by day the paper shows through
    Image.fromarray(np.dstack([rgb.clip(0, 255), alpha]).astype("uint8")).save(path)


@functools.cache
def paper(h, w):
    return np.random.default_rng(5).normal(0, 1, (h, w, 1)).astype("float32")


def grain(im, amount=.016 if LIGHT else .045):
    """Printed-paper grain. The same on every frame, so it does not flicker."""
    a = np.asarray(im, "float32")
    return Image.fromarray((a * (1 + amount * paper(*a.shape[:2]))).clip(0, 255).astype("uint8"))


def wave(t, k=1, ph=0.0):
    return math.sin(2 * math.pi * (k * t + ph))


def smoke(t, x, y, height, width, ph=0.0):
    """A ribbon that curls more as it rises and thins out into tips."""
    left, right = [], []
    for i in range(61):
        u = i / 60
        cx = x + 58 * u ** 1.2 * wave(1.25 * u - t, 1, ph) + 24 * u * wave(2.6 * u - t, 1, ph)
        half = width * math.sin(math.pi * u) ** .7 * (.18 + .82 * (.5 + .5 * wave(2.2 * u - t, 1, ph + .3)) ** 2)
        left.append(f"{cx - half:.1f} {y - height*u:.1f}")
        right.append(f"{cx + half:.1f} {y - height*u + half*.8:.1f}")
    return f'<path d="M{" L".join(left + right[::-1])}Z" fill="{BONE}" stroke="none"/>'


def ember(t, i, w, h):
    """Position, size and strength of one drifting ember."""
    a, b, c = (i * .618) % 1, (i * .377) % 1, (i * .149) % 1
    q = (t + a) % 1
    return w * (b + .10 * q) + 10 * wave(q, 1, c), h * (1.02 - (.45 + .5 * c) * q), 1.6 + 2.6 * c, math.sin(math.pi * q)


def embers(t, x, w, h, n):
    return "".join(f'<ellipse cx="{x + ex:.1f}" cy="{ey:.1f}" rx="{s*1.5:.1f}" ry="{s*.8:.1f}" transform="rotate({-50 + 40*wave(t, 1, i/7):.0f} {x + ex:.1f} {ey:.1f})" fill="{"#e0272c" if i % 4 else BONE}" stroke="none" opacity="{a:.2f}"/>'
                   for i in range(n) for ex, ey, s, a in [ember(t, i, w, h)])


def zzz(t, x, y, size, n=3):
    out = ""
    for i in range(n):
        q = (t + i / n) % 1
        z = size * (.45 + .55 * q)
        out += f'<path d="M{x + 46*q + 5*wave(q):.1f} {y - 78*q:.1f}h{z:.1f}l-{z:.1f} {z:.1f}h{z:.1f}" stroke="{BONE}" stroke-width="{z/5:.1f}" opacity="{min(1, 5*q, 3*(1-q)):.2f}"/>'
    return out


def room(t):
    breath = 1 + .035 * (1 - math.cos(2 * math.pi * t)) / 2

    def screen(x, y, w, h, seed, laps):
        """Code scrolling up; the pattern repeats every 5 lines of 13px."""
        s = f'<rect x="{x-8}" y="{y-8}" width="{w+16}" height="{h+16}" rx="5" fill="{INK}" stroke="{ASH}" stroke-width="2"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{SCREEN}"/><svg x="{x}" y="{y+6}" width="{w}" height="{h-26}">'
        for i in range(h // 13 + 5 * laps + 1):
            n = (i * 37 + seed) % 5
            s += f'<rect x="{14+[0, 14, 28, 28, 14][n]}" y="{i*13 - 65*laps*t:.1f}" width="{(w-60)*[.7,.45,.8,.35,.6][n]:.0f}" height="5" fill="{[BONE, ASH, RED, ASH, BONE][n]}"/>'
        typed = min(int(t * N) % 20, 14) * w // 26
        return s + f'</svg><rect x="{x+14}" y="{y+h-15}" width="{typed}" height="5" fill="{BONE}"/><rect x="{x+18+typed}" y="{y+h-18}" width="7" height="11" fill="#e0272c"/>'
    code = screen(972, 206, 224, 134, 2, 2) + screen(1220, 218, 130, 122, 4, 1) + screen(818, 218, 130, 122, 1, 1)
    books = "".join(f'<rect x="{x}" y="{124-h}" width="{w}" height="{h}" fill="{c}" stroke="{INK}" stroke-width="3"/>' for x, w, h, c in [(1454, 15, 52, ASH), (1470, 19, 42, BLOOD), (1490, 13, 56, BONE)])
    cloud = lambda y, l, ph, o: "".join(f'<path d="M{x:.0f} {y}c{l*.2:.0f}-9 {l*.3:.0f}-1 {l*.45:.0f}-7s{l*.4:.0f}-2 {l*.55:.0f} 5c-{l*.3:.0f} 6-{l*.6:.0f} 1-{l:.0f} 2z" fill="{INK}" opacity="{o}"/>' for x in [((t + ph) % 1) * (640 + l) - l])
    flap = 7 * wave(t, 8)
    birds = "".join(f'<path d="M{x-11} {y-flap:.1f}q6-5 11 {flap+2:.1f}q5-{flap+7:.1f} 11-{2 if flap < 0 else flap:.1f}" stroke="{INK}" stroke-width="3.5"/>' for dx, dy in [(0, 0), (-30, 13), (-52, -7)] for x, y in [(round(60 + 620*t + dx), round(92 - 46*t + dy))])
    roofs = f'<path d="M0 300V232l18-8 66-26 66 26 18 8v-22h44v-34h10v34h30v30l20-10 58-24 58 24 20 10v-14h34v-8h52v22l16-8 62-28 62 28 26 10V300Z" fill="{INK}"/><path d="M58 236v14M84 236v14M110 236v14M226 232h12M300 240v12M330 240v12M452 206h10M452 222h10M560 240v14" stroke="{RED}" stroke-width="6" opacity=".9"/>'
    look = .60 < t < .70  # the cat opens one eye, once a loop
    twitch = 9 * math.sin(math.pi * (t - .57) / .06) if .57 < t < .63 else 0
    glint = (t - .42) / .16
    eye = f'<path d="M1394 337c5-8 14-8 18 0-4 7-13 7-18 0z" fill="#ff3a3f" stroke-width="3"/><path d="M1403 333v7" stroke-width="3"/>' if look else '<path d="M1396 338c4 6 11 6 14 0" stroke-width="4"/>'
    shine = f'<path d="M-3 {-8 - 280*glint:.0f}v-34" stroke="#fff" stroke-width="5" opacity="{math.sin(math.pi*glint):.2f}"/>' if 0 < glint < 1 else ""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="500" viewBox="0 0 1600 500"><defs>
<radialGradient id="halo" cx="1084" cy="196" r="{430 + 14*wave(t):.0f}" gradientUnits="userSpaceOnUse"><stop offset=".3" stop-color="{HALO}" stop-opacity=".55"/><stop offset="1" stop-color="{HALO}" stop-opacity="0"/></radialGradient>
<linearGradient id="steel" x2="0" y2="1"><stop stop-color="{BONE}"/><stop offset="1" stop-color="{ASH}"/></linearGradient></defs>
<rect width="1600" height="500" fill="{INK}"/><rect x="560" width="1040" height="500" fill="url(#halo)"/>
<g fill="none" stroke-linejoin="round" stroke-linecap="round">
<svg x="764" y="18" width="640" height="300"><rect width="640" height="300" fill="{PANE}"/><image href="moon.png" x="130" y="-6" width="380" height="380"/>{cloud(84, 330, .1, .8)}{cloud(142, 260, .55, .7)}{cloud(48, 200, .8, .55)}{birds}{roofs}</svg>
<path d="M764 18h640v300h-640zM977 18v300M1191 18v300M764 118h640" stroke="{INK}" stroke-width="13"/><path d="M756 10h656v316h-656z" stroke="{ASH}" stroke-width="2"/>
<rect x="1446" y="124" width="136" height="7" fill="{BONE}"/>{books}
<path d="M1518 122l4-13h38l4 13z" fill="{BLOOD}" stroke="{INK}" stroke-width="2"/><path d="M1540 108c-2-14 14-16 6-30s-18-10-12-24" stroke="{ASH}" stroke-width="6"/><path d="M1508 62c4-14 26-14 32-6 10-8 28 0 26 10-10 8-22 2-28 2-10 8-26 4-30-6zM1536 88c6-10 24-12 34-2 4 8-8 12-16 10-8 2-16-2-18-8zM1518 40c6-10 26-10 30 0-6 8-24 8-30 0z" fill="{BONE}" stroke="{INK}" stroke-width="3"/>
{smoke(t, 712, 318, 292, 11)}{smoke(t, 722, 318, 200, 6, .45)}
{code}<path d="M814 210h138M966 198h236M1216 210h138" stroke="{RED}" stroke-width="3"/><path d="M1186 206h26v26h-26z" fill="{BONE}" stroke="{INK}" stroke-width="3" transform="rotate(6 1199 219)"/><path d="M1191 215h15M1191 222h10" stroke="{RED}" stroke-width="2.5" transform="rotate(6 1199 219)"/><path d="M1074 348h20v16h-20zM1036 364h96M876 348h16v16M1278 348h16v16" fill="{INK}" stroke="{INK}" stroke-width="8"/>
<!-- mug -->
<path d="M696 322h36v40h-36zM732 332c18 0 18 22 0 22" fill="{COAL}" stroke="{BONE}" stroke-width="4"/><path d="M704 334v20" stroke="{RED}" stroke-width="4"/>
<!-- desk -->
<rect x="596" y="364" width="974" height="20" fill="{COAL}"/><path d="M596 364h974" stroke="{BONE}" stroke-width="4"/><path d="M900 368h370l34 16H866z" fill="{RED}" opacity="{.42 + .1*wave(t):.2f}"/><path d="M620 376h180M860 378h90M1180 376h260" stroke="{ASH}" stroke-width="2"/>
<path d="M640 384v116M1530 384v116" stroke="{COAL}" stroke-width="22"/><path d="M631 386v114M1521 386v114" stroke="{ASH}" stroke-width="3"/>
<rect x="990" y="351" width="184" height="12" rx="3" fill="{COAL}" stroke="{ASH}" stroke-width="3"/><path d="M1002 357h160" stroke="{BONE}" stroke-width="2" stroke-dasharray="6 5"/>
<!-- sword leaning on the desk -->
<g transform="translate(586 500) rotate(11)"><path d="M-7 0V-296H7V0Z" fill="{COAL}" stroke="{ASH}" stroke-width="2"/><path d="M-4-6V-290" stroke="{BONE}" stroke-width="2"/>{shine}<path d="M-8-246h16M-8-236h16" stroke="{RED}" stroke-width="6"/><path d="M8-240c26 20 6 44 18 70" stroke="{RED}" stroke-width="4"/>
<ellipse cy="-300" rx="21" ry="7" fill="url(#steel)" stroke="{INK}" stroke-width="3"/><path d="M-8-306V-398H8V-306Z" fill="{COAL}" stroke="{ASH}" stroke-width="2"/><path d="M-7-312l14-14M-7-332l14-14M-7-352l14-14M-7-372l14-14M7-312l-14-14M7-332l-14-14M7-352l-14-14M7-372l-14-14" stroke="{BONE}" stroke-width="3"/><path d="M-9-400H9" stroke="{BONE}" stroke-width="6"/></g>
<!-- cat -->
<g transform="translate(0 364) scale(1 {breath:.4f}) translate(0 -364)" stroke="{INK}" stroke-width="5">
<path d="M1372 362C1372 316 1414 292 1466 294C1524 296 1550 326 1546 362Z" fill="{BONE}"/><path d="M1400 360C1440 344 1500 346 1544 340L1546 362H1390Z" fill="{ASH}" stroke="none"/>
<path d="M1372 362C1372 316 1414 292 1466 294C1524 296 1550 326 1546 362Z"/><path d="M1458 362c0-14 38-14 38 0" fill="{BONE}"/>
<path d="M1420 303C1450 290 1510 294 1534 328" stroke="{RED}" stroke-width="4"/><path d="M1464 298l4 26 6-25zM1488 300l3 27 8-24zM1512 308l0 26 11-20z" fill="{INK}" stroke-width="2"/></g>
<g stroke="{INK}" stroke-width="5" transform="translate(0 {(1-breath)*40:.2f})"><path d="M1352 328l2-34 22 17h22l22-17 2 34c6 24-12 36-35 36s-41-12-35-36z" fill="{BONE}"/>
<path d="M1396 311l22-17 2 30z" fill="{BONE}" transform="rotate({twitch:.1f} 1408 316)"/><path d="M1362 312l1-8 7 6M1412 312l-1-8-7 6" stroke="{RED}" stroke-width="4"/><path d="M1364 338c4 6 11 6 14 0M1384 348h6l-3 3z" stroke-width="4"/>{eye}</g>
<g transform="rotate({13*wave(t):.2f} 1530 368)"><path d="M1530 366C1540 398 1520 416 1532 448" stroke="{INK}" stroke-width="22"/><path d="M1530 366C1540 398 1520 416 1532 448" stroke="{BONE}" stroke-width="13"/></g>{zzz(t, 1432, 262, 20)}
<!-- chair -->
<path d="M984 500V436C984 404 1008 394 1084 394S1184 404 1184 436V500Z" fill="{INK}" stroke="{ASH}" stroke-width="3"/><path d="M1006 500v-58c0-18 20-24 78-24s78 6 78 24v58" stroke="{COAL}" stroke-width="5"/>
{embers(t, 600, 960, 500, 18)}
</g></svg>'''


TOOLS = ("wirecheck", "capproof", "mcpfuzz", "agentreplay")
LINES = ("cuts the false \"done\"", "tests the spend cap", "strikes the server", "remembers every move")


def scenes(t):
    """One wide loop per project, 1600x360 each. The art is drawn on a 640x200 board and scaled up."""
    disc = lambda x, y, d, o=1: f'<image href="moon.png" x="{x-d/2:.1f}" y="{y-d/2:.1f}" width="{d}" height="{d}" opacity="{o:.2f}"/>'
    # wirecheck: a red line crosses the diff and strikes the wrong line
    y, cut = 100 - 74 * math.cos(2 * math.pi * t), max(0, min(1, (t - .32) / .06)) * (t < .86)
    wire = "".join(f'<rect x="60" y="{28+i*28}" width="{w}" height="10" fill="{BONE if abs(33 + i*28 - y) < 20 else ASH}" stroke="none"/>' for i, w in enumerate([300, 220, 340, 260, 180, 300]))
    wire += f'<path d="M36 {y:.1f}H420" stroke="{RED}" stroke-width="3"/>'
    wire = disc(518, 98, 190, .35 + .65 * bool(cut)) + wire
    wire += f'<path d="M44 98L{44 + 380*cut:.0f} {98 - 20*cut:.0f}L44 90Z" fill="#e0272c"/><path d="M484 62l68 72M552 62l-68 72" stroke="{INK}" stroke-width="18"/>' if cut else f'<path d="M480 100l26 28 54-64" stroke="{BONE}" stroke-width="16"/>'
    # capproof: spend climbs past the cap line and turns red
    up = min(1, t / .7)
    heights = [150 * (i + 1) / 11 * max(0, min(1, up * 11 - i)) for i in range(11)]
    cap = "".join(f'<rect x="{66+i*46}" y="{172-h:.0f}" width="30" height="{h:.0f}" fill="{BONE}" stroke="none"/>' + (f'<rect x="{66+i*46}" y="{172-h:.0f}" width="30" height="{h-90:.0f}" fill="#ff4a4f" stroke="none"/>' if h > 90 else "") for i, h in enumerate(heights))
    cap = f'<svg width="640" height="172">{disc(420, 250 - 150 * (.5 - .5*math.cos(2*math.pi*t)), 210, .9)}</svg>' + cap
    cap += f'<path d="M50 172H590" stroke="{ASH}" stroke-width="3"/><path d="M40 82H600" stroke="{RED}" stroke-width="4" stroke-dasharray="16 12"/>'
    # mcpfuzz: blades fly at the server, it shakes on each hit
    hit = (3 * t) % 1
    dx = 9 * math.sin(hit * 40) * max(0, 1 - hit * 5)
    fuzz = "".join(f'<path d="M{40 + 350*q:.0f} {y}l64-7 18 7-18 7z" fill="{RED if i % 2 else BONE}"/><path d="M{-10 + 350*q:.0f} {y}h36" stroke="{ASH}" stroke-width="3"/>' for i, (y, o) in enumerate([(50, 0), (100, .33), (150, .66)]) for q in [(t + o) % 1])
    fuzz += f'<g transform="translate({dx:.1f})"><rect x="470" y="24" width="116" height="152" rx="4" fill="{COAL}" stroke="{BONE}" stroke-width="4"/><path d="M470 74h116M470 126h116" stroke="{BONE}" stroke-width="3"/><path d="M490 50h38M490 100h38M490 150h38" stroke="{ASH}" stroke-width="6"/>' + "".join(f'<circle cx="560" cy="{y}" r="6" fill="{"#e0272c" if hit < .4 else BLOOD}"/>' for y in (50, 100, 150)) + '</g>'
    # agentreplay: a cassette plays
    reel = lambda x: f'<g transform="translate({x} 92) rotate({120*t:.1f})"><circle r="33" fill="{INK}"/>{disc(0, 0, 66)}<path d="M0-9V-31M8 4L27 15M-8 4L-27 15" stroke="{INK}" stroke-width="7"/><circle r="9" fill="{BONE}"/></g>'
    tape = f'<rect x="170" y="18" width="300" height="164" rx="8" fill="{COAL}" stroke="{BONE}" stroke-width="4"/><path d="M172 36h296" stroke="{RED}" stroke-width="8" stroke-linecap="butt"/><rect x="200" y="50" width="240" height="86" rx="43" fill="{INK}" stroke="{ASH}" stroke-width="3"/>{reel(252)}{reel(388)}<path d="M226 180l14-24h160l14 24" stroke="{ASH}" stroke-width="3"/>'
    bars_ = "".join(f'<path d="M{x} {100-h:.0f}v{2*h:.0f}" stroke="{RED if i == 2 else BONE}" stroke-width="6"/>' for i in range(5) for h in [16 + 14*wave(t, 2, i*.21) + 8*wave(t, 3, i*.37)] for x in (54 + i*20, 506 + i*20))
    glow = (.25 + .35 * bool(cut), .2 + .5 * up, .25 + .5 * max(0, 1 - 2 * hit), .35 + .12 * wave(t))
    return "".join(f'''<svg xmlns="http://www.w3.org/2000/svg" style="display:block" width="1600" height="360"><defs><radialGradient id="h{j}" cx="1100" cy="180" r="620" gradientUnits="userSpaceOnUse"><stop stop-color="{HALO}" stop-opacity="{glow[j]:.2f}"/><stop offset="1" stop-color="{HALO}" stop-opacity="0"/></radialGradient></defs>
<rect width="1600" height="360" fill="{INK}"/><rect width="1600" height="360" fill="url(#h{j})"/><path d="M64 122h40" stroke="{RED}" stroke-width="3"/>
<text x="58" y="216" font-family="Segoe UI Black" font-size="{84 if j < 3 else 76}" fill="{TYPE}">{TOOLS[j]}</text><text x="64" y="264" font-family="Consolas" font-size="26" fill="{BONE}">{LINES[j]}</text>
<g fill="none" stroke-linecap="round" stroke-linejoin="round"><g transform="translate(640 36) scale(1.45)">{body}</g>{embers((t + j*.23) % 1, 560, 1040, 360, 9)}</g></svg>''' for j, body in enumerate((wire, cap, fuzz, tape + bars_)))


def name(im, t):
    """The name, cut by one stroke: flash, slide apart, close again."""
    f = lambda n, z: ImageFont.truetype(rf"C:\Windows\Fonts\{n}", z)
    d = ImageDraw.Draw(im)
    d.rectangle((64, 82, 104, 85), fill=RED)
    d.text((120, 72), "DAY SHIFT" if LIGHT else "NIGHT SHIFT", font=f("consola.ttf", 22), fill=BONE)
    d.text((64, 408), "Backend & AI infrastructure", font=f("consola.ttf", 26), fill=BONE)
    word = Image.new("L", (600, 500))
    w = ImageDraw.Draw(word)
    w.text((58, 116), "NAMAN", font=f("seguibl.ttf", 112), fill=255)
    w.text((58, 228), "VERMA", font=f("seguibl.ttf", 112), fill=255)
    (x0, y0), (x1, y1) = (24, 336), (586, 178)
    top = Image.new("L", word.size)
    ImageDraw.Draw(top).polygon([(0, 0), (600, 0), (600, y1 - 4), (x1, y1), (x0, y0), (0, y0 + 7)], fill=255)
    apart = 0 if t < .1 else min(1, (t - .1) / .04) if t < .6 else max(0, 1 - (t - .6) / .25) ** 2
    lower = Image.new("L", word.size)
    lower.paste(ImageChops.multiply(word, ImageChops.invert(top)), (round(-10 * apart), round(7 * apart)))
    im.paste(Image.new("RGB", word.size, TYPE), (0, 0), ImageChops.lighter(ImageChops.multiply(word, top), lower))
    if .06 < t < .85:
        go, fade = min(1, (t - .06) / .06), 1 if t < .6 else 1 - (t - .6) / .25
        cut = Image.new("L", (1200, 1000))  # drawn at double size for clean edges
        ex, ey = x0 + (x1 - x0) * go, y0 + (y1 - y0) * go
        mx, my, h = (x0 + ex) / 2, (y0 + ey) / 2 + 3 * apart, 1 + 4.5 * fade
        ImageDraw.Draw(cut).polygon([(2*x0, 2*y0), (2*mx, 2*(my - h)), (2*ex, 2*ey), (2*mx, 2*(my + h))], fill=255)
        cut = cut.resize(word.size, Image.LANCZOS)
        hot = max(0, 1 - abs(t - .12) / .06)
        halo = cut.filter(ImageFilter.GaussianBlur(9)).point(lambda v: int(min(255, v * (1.1 + 1.6 * hot)) * fade))
        im.paste(Image.new("RGB", word.size, RED), (0, 0), halo)
        im.paste(Image.new("RGB", word.size, (224, int(39 + 200 * hot), int(44 + 195 * hot))), (0, 0), cut)
    return im


# the open eye in portrait-source*.webp, as (x, upper edge, lower edge) on the 1254 px picture
EYE = ([(725, 285, 290), (740, 285, 301), (760, 288, 308.5), (775, 295, 311), (788, 304, 316)] if LIGHT else
       [(731, 285, 286), (745, 285, 296), (760, 289, 306), (775, 296, 310), (788, 307, 316)])


def closed(px, shut):
    """The picture with the eyelid lowered: the lash line slides down and plain skin follows it."""
    x0, x1, top = EYE[0][0], EYE[-1][0], 250
    xs = np.arange(x0, x1 + 1)
    up, lo = (np.interp(xs, [e[0] for e in EYE], [e[k] for e in EYE]) for k in (1, 2))
    lash = 10  # height of the lash band
    my, mx = np.mgrid[top:330, x0:x1 + 1].astype("float32")
    drop = shut * (lo - up)
    out, area = px.copy(), px[top:330, x0:x1 + 1]
    moved = cv2.remap(px, mx, (my - drop).astype("float32"), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    skin = np.median(px[318:340, 735:756].reshape(-1, 3), 0)
    shade = 1 - .16 * np.clip((my - up + lash) / 24, 0, 1)[..., None]  # the lid curves away from the light
    soft = lambda v: np.clip(v + .5, 0, 1)[..., None]
    under, lid_, band = soft(my - up - drop), soft(my - up + lash), soft(my - (up - lash + drop))
    new = area * (1 - lid_) + lid_ * ((1 - band) * skin * shade + band * moved)
    out[top:330, x0:x1 + 1] = np.where(shut > 0, new * (1 - under) + area * under, area)
    return out


def lid(i):
    """How far the eye is shut at frame i of 60: a slow close, a held second, a clean opening. Far from the loop's ends, so it never gets cut."""
    v = float(np.interp(i, [17, 26, 36, 41], [0, 1, 1, 0]))
    return round(v * v * (3 - 2 * v) * 10) / 10


BIG, CROP = 836, (117, 0, 717, 600)  # drawn large, then cut in close on the face


@functools.cache
def face(shut):
    px = closed(np.asarray(Image.open(SOURCE).convert("RGB"), "float32"), shut)
    return cv2.resize(px, (BIG, BIG), interpolation=cv2.INTER_AREA)


@functools.cache
def drift():
    """How far each part of the picture may move, in pixels: hair, smoke, robe."""
    px, s = face(0.0), BIG / 1254
    y, x = (np.mgrid[0:BIG, 0:BIG] / s).astype("float32")
    step = lambda v, lo, hi: np.clip((v - lo) / (hi - lo), 0, 1) ** 2 * (3 - 2 * np.clip((v - lo) / (hi - lo), 0, 1))
    blob = lambda cx, cy, rx, ry: np.exp(-((x - cx) / rx) ** 2 - ((y - cy) / ry) ** 2)
    hair = (blob(975, 400, 75, 210) + blob(240, 440, 95, 120) + blob(950, 130, 120, 70) + .8 * blob(330, 170, 90, 90)
            + .7 * blob(380, 600, 50, 70) + .45 * blob(600, 440, 70, 70)).clip(0, 1) * (1.25 if LIGHT else 1 - step(np.hypot(x - 635, y - 370), 440, 520))
    pale = ((px.max(2) > 105) & (px.max(2) - px.min(2) < 40)).astype("float32")
    zone = ((x < 200) & (y < 500)) | ((x > 815) & (y > 440) & (y < 1190) & ((x > 1000) | (y > 640)))
    wisps = (cv2.GaussianBlur(pale * zone, (0, 0), 26 * s) * 2.6).clip(0, 1) * (1 - blob(850, 1060, 110, 170)).clip(0, 1)
    edge = step(np.minimum(np.minimum(x, 1254 - x), y), 0, 70)  # nothing moves at the border, so nothing smears
    wisps = wisps * edge * (not LIGHT)
    robe = step(y, 620, 1254) * step(1254 - y, 0, 60)
    red = np.clip((px[..., 0] - 1.9 * px[..., 1]) / 90, 0, 1)[..., None]
    return s, x, y, hair, wisps, robe, red


def portrait(i):
    """Naman's own picture, set in motion: the eye closes and opens, wind in the hair, moving smoke, breath, embers."""
    (s, x, y, hair, wisps, robe, red), t, shut = drift(), i / N, lid(i)
    tau = 2 * np.pi
    gust = np.sin(tau * (2 * t - y / 420 + x / 900)) + .45 * np.sin(tau * (3 * t - y / 230 + .3))
    curl = tau * (t - y / 520 + x / 700)
    dx = 12 * hair * gust + 19 * wisps * np.sin(curl)
    dy = 5 * hair * np.cos(tau * (2 * t - x / 380)) + 15 * wisps * np.cos(curl + .8) + 7 * robe * np.sin(tau * t)
    a = cv2.remap(face(shut), ((x - dx) * s).astype("float32"), ((y - dy) * s).astype("float32"), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    flare = max(0, 1 - abs(i - 41) / (4 if i < 41 else 13)) if i > 37 else 0  # the eye burns brightest as it opens
    glow, core = (Image.new("RGB", (BIG, BIG)) for _ in (0, 1))
    p = (.35 + .15 * wave(t) + .9 * flare) * (1 - shut)
    ImageDraw.Draw(glow).ellipse([v * s for v in (722, 268, 794, 326)], fill=(int(170 * p), int(8 * p), int(8 * p)))
    ImageDraw.Draw(glow).polygon([v * s for v in (756, 286, 762, 306, 760 + 215 * min(1, p), 272)], fill=(int(190 * p), int(10 * p), int(10 * p)))
    ImageDraw.Draw(core).ellipse([v * s for v in (738, 287, 772, 309)], fill=(int(150 * p), int(20 * p), int(20 * p)))
    light = (1 - .22 * shut * (not LIGHT)) * (1 + (.10 * wave(t) + .22 * flare) * red * (not LIGHT))
    a = a * light + np.asarray(glow.filter(ImageFilter.GaussianBlur(13 * s)), "float32") + np.asarray(core.filter(ImageFilter.GaussianBlur(5 * s)), "float32")
    im = Image.fromarray(a.clip(0, 255).astype("uint8"))
    spark = Image.new("L", im.size)
    d = ImageDraw.Draw(spark)
    for k in range(16):
        ex, ey, r, o = ember(t, k, BIG, BIG)
        d.ellipse((ex - r * 1.3, ey - r * .8, ex + r * 1.3, ey + r * .8), fill=int(255 * o))
    im.paste(Image.new("RGB", im.size, RED if LIGHT else "#e0272c"), (0, 0), spark)
    return im.crop(CROP)


def main():
    """Frames go to disk one by one and ffmpeg joins them, so this runs in little memory."""
    OUT.mkdir(exist_ok=True)
    end = "-light" if LIGHT else ""
    draft = "draft" in sys.argv
    steps = [STILL] if draft else range(N)
    row = 500 + 4 * 360  # the room, then the four project scenes
    page = lambda i: f'<div style="height:{row}px;width:1600px;overflow:hidden">{room(i / N).replace("<svg ", "<svg style=display:block ", 1)}{scenes(i / N)}</div>'
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        tmp = pathlib.Path(tmp)
        moon(tmp / "moon.png")
        keep = lambda im, tool, i: im.save(tmp / f"{tool}-{i:03d}.png", compress_level=1)
        only = "portrait" in sys.argv
        for batch in [] if only else [steps[i:i + 6] for i in range(0, len(steps), 6)]:
            sheet = shoot("".join(map(page, batch)), 1600, row * len(batch), tmp, "sheet")
            for k, i in enumerate(batch):
                cut = lambda y, h: sheet.crop((0, k * row + y, 1600, k * row + y + h))
                keep(grain(name(cut(0, 500), i / N)), "room", i)
                for j, tool in enumerate(TOOLS):
                    keep(grain(cut(500 + 360 * j, 360)).resize((1280, 288), Image.LANCZOS), tool, i)
        for k in [STILL * 2] if draft else range(N * 2):  # twice the frames of the rest, so the eyelid moves smoothly
            keep(portrait(k / 2), "portrait", k)
        for tool in ("portrait",) if only else ("room", *TOOLS, "portrait"):
            Image.open(tmp / f"{tool}-{STILL * (1 + (tool == 'portrait')):03d}.png").save(OUT / f"{tool}{end}.png", optimize=True)
            if not draft:
                loop = OUT / f"{tool}{end}.webp"
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(1000 // MS * (1 + (tool == "portrait"))), "-i", str(tmp / f"{tool}-%03d.png"),
                                "-c:v", "libwebp_anim", "-pix_fmt", "yuv420p", "-quality", "80" if tool == "portrait" else "88", "-compression_level", "3", "-loop", "0", str(loop)], check=True)
                assert Image.open(loop).n_frames > N // 2  # ffmpeg merges frames that do not change


main()

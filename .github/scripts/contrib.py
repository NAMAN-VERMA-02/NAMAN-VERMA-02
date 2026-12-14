"""Draw my contribution year three ways (skyline, orbit, vitals), each in a dark and a light version.

Writes assets/contrib-<design>-<theme>.svg from live GitHub GraphQL data. Run daily by the profile-refresh workflow.
"""
import datetime as dt, html, json, math, os, random, urllib.request

USER = "NAMAN-VERMA-02"
SANS = "'Segoe UI',Inter,-apple-system,'Helvetica Neue',Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
SKIP = {"HTML", "CSS", "SCSS", "Dockerfile", "Shell", "Batchfile", "PowerShell", "Makefile", "Jupyter Notebook"}
Q = """{user(login:"%s"){
  contributionsCollection{totalCommitContributions totalIssueContributions totalPullRequestContributions
    totalPullRequestReviewContributions totalRepositoryContributions
    contributionCalendar{totalContributions weeks{contributionDays{date contributionCount weekday}}}}
  repositories(first:100,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){nodes{stargazerCount forkCount
    languages(first:10,orderBy:{field:SIZE,direction:DESC}){edges{size node{name color}}}}}}}"""
BASE = {"dark": dict(bg="#0d1117", ink="#e6edf3", mute="#8b949e", faint="#30363d"),
        "light": dict(bg="#ffffff", ink="#1f2328", mute="#59636e", faint="#d0d7de")}
e = html.escape


def fetch(token):
    req = urllib.request.Request("https://api.github.com/graphql", data=json.dumps({"query": Q % USER}).encode(),
                                 headers={"Authorization": f"Bearer {token}"})
    r = json.load(urllib.request.urlopen(req, timeout=30))
    assert "data" in r and r["data"]["user"], r
    u = r["data"]["user"]
    cc, nodes = u["contributionsCollection"], u["repositories"]["nodes"]
    langs = {}
    for repo in nodes:
        for ed in repo["languages"]["edges"]:
            name = ed["node"]["name"]
            if name not in SKIP:
                langs[name] = (langs.get(name, (0,))[0] + ed["size"], ed["node"]["color"] or "#8b949e")
    return dict(weeks=[[(d["date"], d["contributionCount"], d["weekday"]) for d in w["contributionDays"]]
                       for w in cc["contributionCalendar"]["weeks"]],
                total=cc["contributionCalendar"]["totalContributions"], commits=cc["totalCommitContributions"],
                prs=cc["totalPullRequestContributions"], reviews=cc["totalPullRequestReviewContributions"],
                issues=cc["totalIssueContributions"], repos=cc["totalRepositoryContributions"],
                stars=sum(n["stargazerCount"] for n in nodes), forks=sum(n["forkCount"] for n in nodes), langs=langs)


def summarize(D):
    """Add the numbers every design shares: flat day list, max, peak, streaks, level cut points, top languages."""
    days = [d for w in D["weeks"] for d in w]
    counts = [c for _, c, _ in days]
    assert days and max(counts) > 0, "GitHub returned an empty calendar; refusing to overwrite the cards"
    nz = sorted(c for c in counts if c)
    cuts = [nz[int(len(nz) * q)] for q in (.25, .5, .75)]
    longest = run = 0
    for c in counts:
        run = run + 1 if c else 0
        longest = max(longest, run)
    i, cur = len(counts) - 1, 0
    if not counts[i]:  # today may still be empty
        i -= 1
    while i >= 0 and counts[i]:
        cur, i = cur + 1, i - 1
    tot = sum(s for s, _ in D["langs"].values()) or 1
    top = sorted(D["langs"].items(), key=lambda kv: -kv[1][0])[:5]
    peak = max(days, key=lambda d: d[1])
    return dict(D, days=days, max=max(counts), cuts=cuts, longest=longest, current=cur, peak=peak,
                start=days[0][0], end=days[-1][0], active=len(nz),
                last30=sum(counts[-30:]) / 30, top=[(n, col, s / tot) for n, (s, col) in top])


def level(D, c):
    return 0 if not c else 1 + sum(c > k for k in D["cuts"])


def nice(date):
    d = dt.date.fromisoformat(date)
    return f"{d:%b} {d.day}"


def shade(hx, f):
    """f < 1 darkens toward black, f > 1 lightens toward white."""
    r, g, b = (int(hx[i:i + 2], 16) for i in (1, 3, 5))
    k = (lambda v: v * f) if f <= 1 else (lambda v: v + (255 - v) * (f - 1))
    return "#%02x%02x%02x" % tuple(max(0, min(255, round(k(v)))) for v in (r, g, b))


def months(D):
    """(index into D['days'], 'Jan') for the first day of each month after the first partial one."""
    return [(i, f"{dt.date.fromisoformat(d):%b}") for i, (d, _, _) in enumerate(D["days"]) if d.endswith("-01")]


def svg(W, H, label, css, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
            f'aria-label="{e(label)}"><title>{e(label)}</title><style>{css}'
            '@media (prefers-reduced-motion:reduce){*{animation:none!important}}</style>' + "".join(body) + "</svg>")


def label_of(D, design):
    return (f"{design}: {D['total']:,} contributions from {D['start']} to {D['end']}; {D['commits']:,} commits, "
            f"{D['prs']} pull requests, {D['reviews']} reviews, {D['issues']} issues; {D['stars']} stars; "
            f"busiest day {nice(D['peak'][0])} with {D['peak'][1]}.")


# ---------------------------------------------------------------- 1. skyline: the year as a city, one tower per day
def skyline(D, theme):
    dark, B = theme == "dark", BASE[theme]
    W, H, ox, y0 = 1200, 640, 70, 468
    cw, fw, dx, dy, sx, sy = 19, 15, 8, -7, 6, -5.25
    tops = (["#1c2333", "#1f7a4a", "#2ea960", "#47d67c", "#9dffc0"] if dark else
            ["#dfe5ea", "#9be9a8", "#40c463", "#2f9e4f", "#1b6b37"])
    win = "#ffd27a" if dark else "#ffffff"
    rnd = random.Random(7)
    css = (f".s{{font-family:{SANS}}}.m{{font-family:{MONO}}}"
           ".b{transform-box:fill-box;transform-origin:50% 100%;animation:rise 1.4s cubic-bezier(.2,.9,.25,1) both}"
           "@keyframes rise{from{transform:scaleY(0)}}"
           ".tw{animation:tw 3.2s ease-in-out infinite alternate}@keyframes tw{from{opacity:.15}to{opacity:.95}}"
           ".st{animation:tw 2.4s ease-in-out infinite alternate}"
           ".f{opacity:0;animation:f .8s ease-out forwards}@keyframes f{to{opacity:1}}"
           ".pin{animation:pin 2s ease-in-out 1.6s infinite alternate}@keyframes pin{to{transform:translateY(-6px)}}")
    sky = ("#03050d", "#0a1230", "#232a5c") if dark else ("#bfe0ff", "#e4f1ff", "#fff1dc")
    o = ['<defs>',
         f'<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/>'
         f'<stop offset=".6" stop-color="{sky[1]}"/><stop offset="1" stop-color="{sky[2]}"/></linearGradient>',
         f'<linearGradient id="water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{"#0b1530" if dark else "#d6ebfa"}"/>'
         f'<stop offset="1" stop-color="{"#03050d" if dark else "#f4f9fd"}"/></linearGradient>',
         '<linearGradient id="fadeg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".55"/>'
         '<stop offset=".7" stop-color="#fff" stop-opacity="0"/></linearGradient>',
         f'<mask id="fade" maskUnits="userSpaceOnUse" x="0" y="{y0}" width="{W}" height="{H - y0}">'
         f'<rect x="0" y="{y0}" width="{W}" height="{H - y0}" fill="url(#fadeg)"/></mask>',
         '<filter id="blur"><feGaussianBlur stdDeviation="1.4"/></filter>',
         '<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>',
         f'<clipPath id="card"><rect width="{W}" height="{H}" rx="22"/></clipPath>']
    for L in range(1, 5):
        o.append(f'<linearGradient id="fr{L}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{shade(tops[L], .8 if dark else .9)}"/>'
                 f'<stop offset="1" stop-color="{shade(tops[L], .32 if dark else .62)}"/></linearGradient>')
    o += ['</defs><g clip-path="url(#card)">', f'<rect width="{W}" height="{H}" fill="url(#sky)"/>']
    if dark:
        o += [f'<circle class="st" style="animation-delay:{rnd.random() * 3:.2f}s" cx="{rnd.uniform(20, W - 20):.0f}" '
              f'cy="{rnd.uniform(16, 330):.0f}" r="{rnd.choice((.7, 1, 1, 1.5)):.1f}" fill="#fff"/>' for _ in range(90)]
        o += ['<circle cx="1080" cy="96" r="46" fill="#fff6d6" opacity=".25" filter="url(#glow)"/>',
              '<circle cx="1080" cy="96" r="26" fill="#fff4d0"/><circle cx="1091" cy="88" r="23" fill="#0a1230" opacity=".9"/>']
    else:
        o += ['<circle cx="1080" cy="100" r="70" fill="#ffd27a" opacity=".35" filter="url(#glow)"/>',
              '<circle cx="1080" cy="100" r="34" fill="#ffcf5c"/>']
    # ground slab, then the city back row first so front towers cover the ones behind
    gx = ox - 8
    o.append(f'<polygon points="{gx},{y0 + 4} {ox + 53 * cw},{y0 + 4} {ox + 53 * cw + 7 * dx},{y0 + 7 * dy - 1} '
             f'{gx + 7 * dx},{y0 + 7 * dy - 1}" fill="{"#111a2e" if dark else "#c9d3dc"}"/>')
    city = ['<g id="city">']
    peak_xy = None
    for d in range(6, -1, -1):
        for w, week in enumerate(D["weeks"]):
            day = next((x for x in week if x[2] == d), None)
            if not day:
                continue
            bx, by = ox + w * cw + d * dx, y0 + d * dy
            date, c, _ = day
            if not c:
                city.append(f'<polygon points="{bx},{by} {bx + fw},{by} {bx + fw + sx},{by + sy} {bx + sx},{by + sy}" fill="{tops[0]}"/>')
                continue
            L, h = level(D, c), 10 + 214 * math.sqrt(c / D["max"])
            top = by - h
            g = [f'<g class="b" style="animation-delay:{.25 + w * .018 + (6 - d) * .04:.2f}s"><title>{nice(date)}: {c}</title>',
                 f'<polygon points="{bx + fw},{top:.1f} {bx + fw + sx},{top + sy:.1f} {bx + fw + sx},{by + sy} {bx + fw},{by}" '
                 f'fill="{shade(tops[L], .22 if dark else .5)}"/>',
                 f'<rect x="{bx}" y="{top:.1f}" width="{fw}" height="{h:.1f}" fill="url(#fr{L})"/>']
            if h > 24:
                cls = ' class="tw"' if rnd.random() < .35 else ""
                for k, wx in enumerate((3.5, 7.5, 11.5)):
                    off = rnd.choice((0, 2, 4, 6))
                    g.append(f'<line{cls} style="animation-delay:{rnd.random() * 3:.1f}s" x1="{bx + wx}" y1="{top + 6:.1f}" '
                             f'x2="{bx + wx}" y2="{by - 4}" stroke="{win}" stroke-width="2" stroke-dasharray="2 {3 + k % 2}" '
                             f'stroke-dashoffset="{off}" opacity="{.75 if dark else .55}"/>')
            g.append(f'<polygon points="{bx},{top:.1f} {bx + fw},{top:.1f} {bx + fw + sx},{top + sy:.1f} {bx + sx},{top + sy:.1f}" '
                     f'fill="{tops[L]}"/></g>')
            city += g
            if (date, c) == D["peak"][:2]:
                peak_xy = (bx + fw / 2 + sx / 2, top + sy)
    city.append('</g>')
    o.append(f'<rect x="0" y="{y0 + 3}" width="{W}" height="{H - y0}" fill="url(#water)"/>')
    o.append(f'<use href="#city" transform="matrix(1 0 0 -1 0 {2 * y0 + 8})" mask="url(#fade)" filter="url(#blur)"/>')
    o += city
    for i, (idx, name) in enumerate(months(D)):
        w = next(k for k, wk in enumerate(D["weeks"]) if any(x[0] == D["days"][idx][0] for x in wk))
        o.append(f'<text x="{ox + w * cw}" y="{y0 + 26}" class="m" font-size="12" fill="{B["mute"]}">{name}</text>')
    if peak_xy:
        px, py = peak_xy
        tx = min(px, W - 150)
        o.append(f'<g class="pin"><line x1="{px:.1f}" y1="{py - 6:.1f}" x2="{px:.1f}" y2="{py - 30:.1f}" stroke="{B["ink"]}" stroke-width="1.5"/>'
                 f'<rect x="{tx - 74:.1f}" y="{py - 58:.1f}" width="148" height="28" rx="14" fill="{B["ink"]}"/>'
                 f'<text x="{tx:.1f}" y="{py - 39:.1f}" class="s" font-size="13" font-weight="700" text-anchor="middle" fill="{B["bg"]}">'
                 f'{nice(D["peak"][0])} · {D["peak"][1]} contribs</text></g>')
    # header
    ink, mute = ("#f5f7ff", "#a9b3d6") if dark else ("#0f1d33", "#46607d")
    o += [f'<text x="48" y="58" class="m f" font-size="13" font-weight="700" letter-spacing="4" fill="{mute}">CONTRIBUTION SKYLINE</text>',
          f'<text x="46" y="118" class="s f" font-size="60" font-weight="800" fill="{ink}" style="animation-delay:.2s">{D["total"]:,}</text>',
          f'<text x="48" y="146" class="s f" font-size="15" fill="{mute}" style="animation-delay:.3s">contributions · {D["start"]} → {D["end"]} · one tower per day</text>']
    stats = [("Commits", D["commits"]), ("Pull requests", D["prs"]), ("Reviews", D["reviews"]), ("Issues", D["issues"]),
             ("Stars", D["stars"]), ("Forks", D["forks"]), ("Longest streak", f'{D["longest"]}d'), ("Active days", D["active"])]
    for i, (k, v) in enumerate(stats):
        x, y = 520 + (i % 4) * 128, 70 + (i // 4) * 58
        o.append(f'<g class="f" style="animation-delay:{.4 + i * .06:.2f}s"><text x="{x}" y="{y}" class="s" font-size="24" font-weight="700" fill="{ink}">'
                 f'{v:,}</text><text x="{x}" y="{y + 19}" class="s" font-size="12" fill="{mute}">{k}</text></g>'
                 if isinstance(v, int) else
                 f'<g class="f" style="animation-delay:{.4 + i * .06:.2f}s"><text x="{x}" y="{y}" class="s" font-size="24" font-weight="700" fill="{ink}">'
                 f'{v}</text><text x="{x}" y="{y + 19}" class="s" font-size="12" fill="{mute}">{k}</text></g>')
    # language strip on the water
    x, y = 48, H - 40
    o.append(f'<text x="{x}" y="{y + 4}" class="m" font-size="12" font-weight="700" letter-spacing="2" fill="{mute}">LANGUAGES</text>')
    x += 112
    for n, col, share in D["top"]:
        o.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{col}"/><text x="{x + 11}" y="{y + 4.5}" class="s" font-size="13" fill="{ink}">'
                 f'{e(n)} <tspan fill="{mute}">{share * 100:.0f}%</tspan></text>')
        x += 34 + 8.2 * len(n) + 30
    o.append(f'<text x="{W - 40}" y="{y + 4}" class="m" font-size="11" text-anchor="end" fill="{mute}">updated {dt.date.today()}</text>')
    o.append(f'</g><rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="22" fill="none" stroke="{B["faint"]}"/>')
    return svg(W, H, label_of(D, "Contribution skyline"), css, o)


# ---------------------------------------------------------------- 2. orbit: the year as one turn of a dial
def orbit(D, theme):
    dark, B = theme == "dark", BASE[theme]
    W, H, cx, cy, r0, R = 1200, 660, 330, 330, 118, 150
    lv = (["#2a3050", "#4656c8", "#6f7dff", "#a98bff", "#f0c6ff"] if dark else
          ["#e3e6f2", "#aab4ff", "#6f7dff", "#5a3fd6", "#35168f"])
    ring = ["#7ee787", "#a98bff", "#ff9bce", "#ffb454", "#56d4ff"] if dark else ["#1a7f37", "#6639ba", "#bf3989", "#bc4c00", "#0969da"]
    css = (f".s{{font-family:{SANS}}}.m{{font-family:{MONO}}}"
           ".r{animation:grow 1.1s cubic-bezier(.2,.8,.2,1) both}@keyframes grow{to{stroke-dashoffset:0}}"
           f".sw{{transform-origin:{cx}px {cy}px;animation:spin 14s linear infinite}}@keyframes spin{{to{{transform:rotate(360deg)}}}}"
           ".f{opacity:0;animation:f .8s ease-out forwards}@keyframes f{to{opacity:1}}"
           ".a{animation:arc 1.6s cubic-bezier(.2,.8,.2,1) both}@keyframes arc{from{stroke-dasharray:0 999}}"
           ".pk{animation:pk 1.8s ease-in-out infinite}@keyframes pk{50%{r:9;opacity:.35}}")
    o = ['<defs>',
         f'<radialGradient id="core"><stop offset="0" stop-color="{"#1d2350" if dark else "#f1f0ff"}"/>'
         f'<stop offset="1" stop-color="{"#0d1117" if dark else "#ffffff"}"/></radialGradient>',
         f'<radialGradient id="halo"><stop offset=".55" stop-color="{lv[2]}" stop-opacity="0"/>'
         f'<stop offset=".8" stop-color="{lv[2]}" stop-opacity="{.16 if dark else .08}"/><stop offset="1" stop-color="{lv[2]}" stop-opacity="0"/></radialGradient>',
         '</defs>',
         f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="22" fill="{B["bg"]}" stroke="{B["faint"]}"/>',
         f'<circle cx="{cx}" cy="{cy}" r="{r0 + R + 30}" fill="url(#halo)"/>']
    # scale rings, labelled with the count they stand for
    for f in (.25, .5, 1):
        rr = r0 + 6 + R * math.sqrt(f)
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{rr:.1f}" fill="none" stroke="{B["faint"]}" stroke-dasharray="2 5"/>'
                 f'<text x="{cx + 4}" y="{cy - rr - 3:.1f}" class="m" font-size="10" fill="{B["mute"]}">{round(D["max"] * f)}</text>')
    # sweep: a soft wedge that circles like a radar
    wedge = []
    for k in range(8):
        a1, a2 = math.radians(-90 - k * 3), math.radians(-90 - (k + 1) * 3)
        rr = r0 + R + 12
        wedge.append(f'<path d="M{cx},{cy}L{cx + rr * math.cos(a1):.1f},{cy + rr * math.sin(a1):.1f}A{rr},{rr} 0 0 0 '
                     f'{cx + rr * math.cos(a2):.1f},{cy + rr * math.sin(a2):.1f}Z" fill="{lv[3]}" opacity="{.16 * (1 - k / 8):.3f}"/>')
    o.append(f'<g class="sw">{"".join(wedge)}<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - r0 - R - 12}" stroke="{lv[3]}" stroke-width="1.5" opacity=".7"/></g>')
    N = len(D["days"])
    for i, (date, c, _) in enumerate(D["days"]):
        a = math.radians(-90 + 360 * (i + .5) / N)
        ca, sa = math.cos(a), math.sin(a)
        if not c:
            o.append(f'<circle cx="{cx + (r0 + 6) * ca:.1f}" cy="{cy + (r0 + 6) * sa:.1f}" r="1.1" fill="{lv[0]}"/>')
            continue
        ln = 6 + R * math.sqrt(c / D["max"])
        o.append(f'<line class="r" style="stroke-dasharray:{ln:.1f};stroke-dashoffset:{ln:.1f};animation-delay:{.2 + 1.6 * i / N:.2f}s" '
                 f'x1="{cx + (r0 + 6) * ca:.1f}" y1="{cy + (r0 + 6) * sa:.1f}" x2="{cx + (r0 + 6 + ln) * ca:.1f}" '
                 f'y2="{cy + (r0 + 6 + ln) * sa:.1f}" stroke="{lv[level(D, c)]}" stroke-width="2.4" stroke-linecap="round">'
                 f'<title>{nice(date)}: {c}</title></line>')
    for idx, name in months(D):
        a = math.radians(-90 + 360 * idx / N)
        r1, r2, rt = r0 + R + 14, r0 + R + 22, r0 + R + 38
        o.append(f'<line x1="{cx + r1 * math.cos(a):.1f}" y1="{cy + r1 * math.sin(a):.1f}" x2="{cx + r2 * math.cos(a):.1f}" '
                 f'y2="{cy + r2 * math.sin(a):.1f}" stroke="{B["mute"]}"/>'
                 f'<text x="{cx + rt * math.cos(a):.1f}" y="{cy + rt * math.sin(a) + 4:.1f}" class="m" font-size="11" '
                 f'text-anchor="middle" fill="{B["mute"]}">{name}</text>')
    # peak marker
    pi = D["days"].index(D["peak"])
    a = math.radians(-90 + 360 * (pi + .5) / N)
    pr = r0 + 6 + 6 + R
    o.append(f'<circle class="pk" cx="{cx + pr * math.cos(a):.1f}" cy="{cy + pr * math.sin(a):.1f}" r="5" fill="{lv[4]}"/>')
    # core
    o += [f'<circle cx="{cx}" cy="{cy}" r="{r0 - 8}" fill="url(#core)" stroke="{B["faint"]}"/>',
          f'<text x="{cx}" y="{cy - 2}" class="s f" font-size="46" font-weight="800" text-anchor="middle" fill="{B["ink"]}">{D["total"]:,}</text>',
          f'<text x="{cx}" y="{cy + 24}" class="s f" font-size="14" text-anchor="middle" fill="{B["mute"]}">contributions</text>',
          f'<text x="{cx}" y="{cy + 48}" class="m f" font-size="11" text-anchor="middle" fill="{B["mute"]}">{D["start"][2:]} → {D["end"][2:]}</text>']
    # right column: activity rings, languages, small stats
    X = 690
    o += [f'<text x="{X}" y="64" class="m f" font-size="13" font-weight="700" letter-spacing="4" fill="{B["mute"]}">ONE YEAR · ONE ORBIT</text>',
          f'<text x="{X}" y="98" class="s f" font-size="24" font-weight="700" fill="{B["ink"]}">Each day is a spoke. Longer means busier.</text>']
    rcx, rcy = X + 104, 236
    items = [("Commits", D["commits"]), ("Pull requests", D["prs"]), ("Reviews", D["reviews"]), ("Issues", D["issues"]), ("New repos", D["repos"])]
    for k, (name, v) in enumerate(items):
        rr = 100 - k * 19
        C = 2 * math.pi * rr
        frac = min(1, math.log10(v + 1) / 4)
        o += [f'<circle cx="{rcx}" cy="{rcy}" r="{rr}" fill="none" stroke="{ring[k]}" stroke-opacity=".14" stroke-width="13"/>',
              f'<circle class="a" style="animation-delay:{.5 + k * .12:.2f}s" cx="{rcx}" cy="{rcy}" r="{rr}" fill="none" stroke="{ring[k]}" '
              f'stroke-width="13" stroke-linecap="round" stroke-dasharray="{frac * C:.1f} {C:.1f}" transform="rotate(-90 {rcx} {rcy})"/>',
              f'<g class="f" style="animation-delay:{.6 + k * .1:.2f}s"><rect x="{X + 240}" y="{150 + k * 36}" width="10" height="10" rx="3" fill="{ring[k]}"/>'
              f'<text x="{X + 260}" y="{160 + k * 36}" class="s" font-size="15" fill="{B["ink"]}">{name}</text>'
              f'<text x="{W - 40}" y="{160 + k * 36}" class="m" font-size="16" font-weight="700" text-anchor="end" fill="{B["ink"]}">{v:,}</text></g>']
    o.append(f'<text x="{X + 240}" y="{338}" class="m" font-size="11" fill="{B["mute"]}">rings on a log scale · full ring = 10,000</text>')
    y = 400
    o.append(f'<text x="{X}" y="{y}" class="m" font-size="12" font-weight="700" letter-spacing="3" fill="{B["mute"]}">LANGUAGES · BYTES OF CODE</text>')
    x, bw = X, W - 40 - X
    for k, (n, col, share) in enumerate(D["top"]):
        w = max(4, bw * share / sum(s for _, _, s in D["top"]) - 3)
        o.append(f'<rect class="f" style="animation-delay:{.8 + k * .08:.2f}s" x="{x:.1f}" y="{y + 16}" width="{w:.1f}" height="12" rx="6" fill="{col}"/>')
        lx, ly = X + (k % 3) * 160, y + 60 + (k // 3) * 26
        o.append(f'<circle cx="{lx + 5}" cy="{ly - 5}" r="5" fill="{col}"/><text x="{lx + 16}" y="{ly}" class="s" font-size="14" fill="{B["ink"]}">'
                 f'{e(n)} <tspan class="m" font-size="12" fill="{B["mute"]}">{share * 100:.1f}%</tspan></text>')
        x += w + 3
    y = 540
    o.append(f'<line x1="{X}" y1="{y}" x2="{W - 40}" y2="{y}" stroke="{B["faint"]}"/>')
    for k, (name, v) in enumerate([("Stars", f'★ {D["stars"]}'), ("Forks", f'⑂ {D["forks"]}'),
                                   ("Busiest day", f'{D["peak"][1]}'), ("Longest streak", f'{D["longest"]} days')]):
        x = X + k * 118
        o.append(f'<text x="{x}" y="{y + 42}" class="s" font-size="22" font-weight="700" fill="{B["ink"]}">{v}</text>'
                 f'<text x="{x}" y="{y + 62}" class="s" font-size="12" fill="{B["mute"]}">{name}</text>')
    o.append(f'<text x="{W - 40}" y="{H - 24}" class="m" font-size="11" text-anchor="end" fill="{B["mute"]}">updated {dt.date.today()}</text>')
    return svg(W, H, label_of(D, "Contribution orbit"), css, o)


# ---------------------------------------------------------------- 3. vitals: the year on a patient monitor (dark) or ECG paper (light)
def vitals(D, theme):
    dark, B = theme == "dark", BASE[theme]
    W, H = 1200, 600
    x0, x1 = 48, 860
    P = (dict(bg="#04080a", minor="#0c2a1c", major="#134430", ecg="#39ff88", pleth="#3cd3ff", amber="#ffbf3c", pink="#ff6fb5",
              ink="#d8ffe9", mute="#5c8f76", frame="#1b2b24") if dark else
         dict(bg="#fffafa", minor="#f8dede", major="#efb4b4", ecg="#b3122e", pleth="#1f4fa8", amber="#9a5b00", pink="#8a1f6a",
              ink="#2a0d12", mute="#8a5a60", frame="#e7c3c3"))
    css = (f".s{{font-family:{SANS}}}.m{{font-family:{MONO}}}"
           ".tr{stroke-dasharray:1;stroke-dashoffset:1;animation:draw 3.2s ease-out .3s forwards}@keyframes draw{to{stroke-dashoffset:0}}"
           f".scan{{animation:scan 7s linear 3.5s infinite}}@keyframes scan{{from{{transform:translateX(0)}}to{{transform:translateX({x1 - x0}px)}}}}"
           ".live{animation:blink 1.2s steps(2,start) infinite}@keyframes blink{to{visibility:hidden}}"
           ".beat{transform-box:fill-box;transform-origin:center;animation:beat 1.1s ease-in-out infinite}"
           "@keyframes beat{0%,100%{transform:scale(1)}12%{transform:scale(1.25)}24%{transform:scale(1)}}"
           ".f{opacity:0;animation:f .8s ease-out forwards}@keyframes f{to{opacity:1}}")
    o = ['<defs>',
         f'<pattern id="minor" width="8" height="8" patternUnits="userSpaceOnUse"><path d="M8 0H0V8" fill="none" stroke="{P["minor"]}" stroke-width=".8"/></pattern>',
         f'<pattern id="major" width="40" height="40" patternUnits="userSpaceOnUse" x="{x0}" y="0"><path d="M40 0H0V40" fill="none" stroke="{P["major"]}" stroke-width="1.2"/></pattern>',
         '<filter id="glow" x="-5%" y="-30%" width="110%" height="160%"><feGaussianBlur stdDeviation="2.2" result="b"/>'
         '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>',
         f'<linearGradient id="scan" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{P["bg"]}" stop-opacity="0"/>'
         f'<stop offset=".8" stop-color="{P["bg"]}" stop-opacity=".9"/><stop offset="1" stop-color="{P["bg"]}"/></linearGradient>',
         f'<clipPath id="plot"><rect x="{x0}" y="80" width="{x1 - x0}" height="400"/></clipPath>',
         '</defs>',
         f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="22" fill="{P["bg"]}" stroke="{P["frame"]}"/>',
         f'<rect x="{x0}" y="80" width="{x1 - x0}" height="400" fill="url(#minor)"/><rect x="{x0}" y="80" width="{x1 - x0}" height="400" fill="url(#major)"/>']
    flt = ' filter="url(#glow)"' if dark else ""
    # header
    o += [f'<circle class="live" cx="{x0 + 6}" cy="46" r="6" fill="{P["ecg"]}"/>',
          f'<text x="{x0 + 22}" y="51" class="m" font-size="14" font-weight="700" letter-spacing="3" fill="{P["ecg"]}">LIVE</text>',
          f'<text x="{x0 + 84}" y="51" class="m" font-size="14" letter-spacing="2" fill="{P["mute"]}">{USER} · CONTRIBUTION VITALS</text>',
          f'<text x="{x1}" y="51" class="m" font-size="13" text-anchor="end" fill="{P["mute"]}">{D["start"]} → {D["end"]}</text>']
    # lead II: one heartbeat per week, its height is that week's total
    wk = [sum(c for _, c, _ in w) for w in D["weeks"]]
    step, base, amp = (x1 - x0) / len(wk), 250, 140
    shape = [(0, 0), (.18, 0), (.26, -.08), (.34, 0), (.42, .1), (.5, -1), (.58, .22), (.66, 0), (.78, -.16), (.9, 0)]
    pts = []
    for k, s in enumerate(wk):
        A = amp * math.sqrt(s / max(wk))
        pts += [(x0 + (k + fx) * step, base + fy * A) for fx, fy in shape]
    pts.append((x1, base))
    ecg = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    o += [f'<text x="{x0 + 10}" y="102" class="m" font-size="12" font-weight="700" fill="{P["ecg"]}">II · ONE BEAT PER WEEK</text>',
          f'<path class="tr" pathLength="1" d="{ecg}" fill="none" stroke="{P["ecg"]}" stroke-width="2.2" stroke-linejoin="round"{flt}/>']
    pk = max(range(len(wk)), key=wk.__getitem__)
    px = x0 + (pk + .5) * step
    o.append(f'<text x="{min(px, x1 - 60):.1f}" y="{base - amp - 12}" class="m f" style="animation-delay:3s" font-size="11" '
             f'text-anchor="middle" fill="{P["ecg"]}">▼ {wk[pk]} that week</text>')
    # pleth: daily counts, 3-day mean
    cs = [c for _, c, _ in D["days"]]
    sm = [sum(cs[max(0, i - 1):i + 2]) / len(cs[max(0, i - 1):i + 2]) for i in range(len(cs))]
    pb, pa, n = 440, 90, len(sm)
    pl = "M" + " L".join(f"{x0 + (x1 - x0) * i / (n - 1):.1f},{pb - pa * math.sqrt(v / max(sm)):.1f}" for i, v in enumerate(sm))
    o += [f'<text x="{x0 + 10}" y="{pb - pa - 14}" class="m" font-size="12" font-weight="700" fill="{P["pleth"]}">PLETH · DAILY</text>',
          f'<path class="tr" style="animation-delay:.8s" pathLength="1" d="{pl}" fill="none" stroke="{P["pleth"]}" stroke-width="1.8"{flt}/>']
    for idx, name in months(D):
        x = x0 + (x1 - x0) * idx / (n - 1)
        o.append(f'<text x="{x:.1f}" y="500" class="m" font-size="11" fill="{P["mute"]}">{name}</text>')
    # the sweep that erases ahead of the trace, with a bright head on lead II
    o += [f'<g clip-path="url(#plot)"><g class="scan"><rect x="{x0 - 60}" y="80" width="64" height="400" fill="url(#scan)"/></g></g>',
          f'<circle r="4" fill="{P["ink"] if dark else P["ecg"]}"{flt}><animateMotion dur="7s" begin="3.5s" repeatCount="indefinite" path="{ecg}"/></circle>']
    # right column: monitor readouts
    X, Y = 890, 80

    def box(y, h, label, color, value, unit, big=48, extra=""):
        o.append(f'<g class="f" style="animation-delay:{.3 + (y - Y) / 900:.2f}s">'
                 f'<rect x="{X}" y="{y}" width="{W - 40 - X}" height="{h}" rx="10" fill="none" stroke="{P["frame"]}"/>'
                 f'<text x="{X + 14}" y="{y + 22}" class="m" font-size="12" font-weight="700" letter-spacing="2" fill="{color}">{label}</text>'
                 f'<text x="{W - 54}" y="{y + 22}" class="m" font-size="11" text-anchor="end" fill="{P["mute"]}">{unit}</text>'
                 f'<text x="{X + 14}" y="{y + h - 16}" class="s" font-size="{big}" font-weight="700" fill="{color}">{value}</text>{extra}</g>')

    heart = (f'<g transform="translate({W - 84} {Y + 58})"><path class="beat" d="M12 21s-8-5.2-8-11a4.6 4.6 0 0 1 8-3 4.6 4.6 0 0 1 8 3c0 5.8-8 11-8 11z" '
             f'fill="{P["ecg"]}"/></g>')
    box(Y, 104, "PULSE", P["ecg"], f'{D["last30"]:.1f}', "contribs/day · 30d", 54, heart)
    box(Y + 116, 92, "TOTAL", P["ink"], f'{D["total"]:,}', "contributions · 1y", 44)
    box(Y + 220, 92, "STREAK", P["amber"], f'{D["current"]}<tspan font-size="20" fill="{P["mute"]}"> / {D["longest"]} best</tspan>', "days", 44)
    grid = [("CMT", D["commits"], P["ecg"]), ("PR", D["prs"], P["pink"]), ("REV", D["reviews"], P["pleth"]), ("ISS", D["issues"], P["amber"])]
    for k, (lab, v, col) in enumerate(grid):
        bx, by = X + (k % 2) * 140, Y + 324 + (k // 2) * 62
        o.append(f'<g class="f" style="animation-delay:{.8 + k * .08:.2f}s"><rect x="{bx}" y="{by}" width="130" height="54" rx="10" fill="none" stroke="{P["frame"]}"/>'
                 f'<text x="{bx + 12}" y="{by + 20}" class="m" font-size="11" font-weight="700" letter-spacing="2" fill="{col}">{lab}</text>'
                 f'<text x="{bx + 118}" y="{by + 42}" class="s" font-size="24" font-weight="700" text-anchor="end" fill="{col}">{v:,}</text></g>')
    # footer: languages as monitor leads + stars
    y = 548
    x = x0
    o.append(f'<text x="{x}" y="{y + 4}" class="m" font-size="12" font-weight="700" letter-spacing="2" fill="{P["mute"]}">LEADS</text>')
    x += 70
    for nm, col, share in D["top"]:
        o.append(f'<rect x="{x}" y="{y - 8}" width="16" height="16" rx="4" fill="{col}"/><text x="{x + 24}" y="{y + 5}" class="s" font-size="13" fill="{P["ink"]}">'
                 f'{e(nm)} <tspan class="m" fill="{P["mute"]}">{share * 100:.0f}%</tspan></text>')
        x += 70 + 8 * len(nm)
    o.append(f'<text x="{W - 40}" y="{y + 5}" class="s" font-size="14" text-anchor="end" fill="{P["ink"]}">★ {D["stars"]} stars · ⑂ {D["forks"]} forks'
             f'<tspan class="m" font-size="11" fill="{P["mute"]}">  ·  updated {dt.date.today()}</tspan></text>')
    return svg(W, H, label_of(D, "Contribution vitals"), css, o)


# ---------------------------------------------------------------- 4. shooter: a ship flies under the grid and shoots every lit day
def shooter(D, theme):
    dark, B = theme == "dark", BASE[theme]
    W, H, ox, oy, c, g, T = 1200, 330, 70, 70, 16, 4, 14
    cols = (["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"] if dark else
            ["#ebedf0", "#9be9a8", "#40c463", "#30a14e", "#216e39"])
    shot, ship_y, n = ("#7ee787" if dark else "#1a7f37"), oy + 7 * (c + g) + 50, len(D["weeks"])
    css = (f".s{{font-family:{SANS}}}.m{{font-family:{MONO}}}"
           f".ship{{animation:fly {T}s linear infinite}}@keyframes fly{{to{{transform:translateX({(n - 1) * (c + g)}px)}}}}"
           f".b{{opacity:0;animation:shot {T}s linear infinite}}"
           "@keyframes shot{0%{opacity:1;transform:translateY(0)}2.5%{opacity:1;transform:translateY(var(--d))}2.6%,100%{opacity:0}}"
           f".h{{transform-box:fill-box;transform-origin:center;animation:hit {T}s ease-out infinite}}"
           f"@keyframes hit{{0%,2%{{transform:scale(1);filter:none}}3%{{transform:scale(1.5);filter:brightness(1.8)}}7%,100%{{transform:scale(1)}}}}"
           ".fl{animation:fl .12s steps(2) infinite}@keyframes fl{to{opacity:.4}}")
    o = [f'<rect width="{W}" height="{H}" rx="22" fill="{B["bg"]}" stroke="{B["faint"]}"/>',
         f'<text x="{ox}" y="40" class="m" font-size="13" font-weight="700" letter-spacing="3" fill="{B["mute"]}">SIGNAL RUN · {D["start"]} → {D["end"]}</text>',
         f'<text x="{W - ox}" y="40" class="m" font-size="13" text-anchor="end" fill="{shot}">SCORE {D["total"]:,} · STREAK {D["current"]}/{D["longest"]}</text>']
    rnd = random.Random(3)
    o += [f'<circle cx="{rnd.uniform(20, W - 20):.0f}" cy="{rnd.uniform(50, H - 20):.0f}" r=".8" fill="{B["mute"]}" opacity=".5"/>' for _ in range(40)]
    for w, week in enumerate(D["weeks"]):
        x, t = ox + w * (c + g), w / max(n - 1, 1) * T
        lit = [(wd, cnt) for _, cnt, wd in week if cnt]
        for _, cnt, wd in week:
            L = level(D, cnt)
            cls = f' class="h" style="animation-delay:{t + .3:.2f}s"' if L else ""
            o.append(f'<rect{cls} x="{x}" y="{oy + wd * (c + g)}" width="{c}" height="{c}" rx="3" fill="{cols[L]}"/>')
        if lit:  # one bullet per week, aimed at the lowest lit day
            top = max(wd for wd, _ in lit)
            d = oy + top * (c + g) + c - (ship_y - 14)
            o.append(f'<rect class="b" style="--d:{d}px;animation-delay:{t:.2f}s" x="{x + c / 2 - 1.5}" y="{ship_y - 14}" width="3" height="10" rx="1.5" fill="{shot}"/>')
    sx = ox + c / 2
    o.append(f'<g class="ship"><g transform="translate({sx} {ship_y})">'
             f'<path class="fl" d="M-5 14 L0 26 L5 14z" fill="#f78166"/>'
             f'<path d="M0 -14 L11 14 L0 8 L-11 14z" fill="{"#58a6ff" if dark else "#0969da"}"/>'
             f'<circle cy="0" r="3.5" fill="{B["bg"]}"/></g></g>')
    return svg(W, H, label_of(D, "Contribution signal run"), css, o)


DESIGNS = {"skyline": skyline, "orbit": orbit, "vitals": vitals, "shooter": shooter}


def write_all(D, out="assets"):
    D = summarize(D)
    os.makedirs(out, exist_ok=True)
    for name, fn in DESIGNS.items():
        for theme in BASE:
            open(f"{out}/contrib-{name}-{theme}.svg", "w", encoding="utf-8", newline="\n").write(fn(D, theme))
    return D


if __name__ == "__main__":
    D = write_all(fetch(os.environ["GITHUB_TOKEN"]))
    print(f"total={D['total']} commits={D['commits']} prs={D['prs']} reviews={D['reviews']} issues={D['issues']} "
          f"stars={D['stars']} forks={D['forks']} peak={D['peak'][:2]} streak={D['current']}/{D['longest']}")

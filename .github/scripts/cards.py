"""Draw the flagship poster cards and keycap link buttons into assets/. Run: python .github/scripts/cards.py assets"""
import sys

OUT = sys.argv[1]
SERIF = "Georgia,'Times New Roman',Times,serif"
SANS = "'Segoe UI',Inter,-apple-system,'Helvetica Neue',Arial,sans-serif"
HEAVY = "'Arial Black','Segoe UI Black','Helvetica Neue',Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
CALM = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def t(x, y, s, size, fill, font=SANS, weight=400, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" {extra}>{s}</text>')


def svg(label, body, css="", w=1440, h=900):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{label}"><style>{css}{CALM}</style>' + "".join(body) + "</svg>\n")


def save(name, text):
    open(f"{OUT}/{name}", "w", encoding="utf-8", newline="\n").write(text)


# ---------------- capproof: a tilted paper bill with a breach stamp ----------------
INK, PAPER, RED, GREEN, MUTED = "#1d1a16", "#f3ede2", "#c8372b", "#2f7d4a", "#867b6c"
zig = "".join(f"L{x} {886 if (x // 30) % 2 else 900}" for x in range(1440, -1, -30))
sheet = f"M24 0H1416a24 24 0 0 1 24 24V900{zig}L0 900V24A24 24 0 0 1 24 0Z"
c = ['<defs><pattern id="h" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
     f'<rect width="14" height="14" fill="{RED}"/><rect width="5" height="14" fill="#a92b21"/></pattern>'
     '<filter id="sh" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="22" stdDeviation="18" '
     'flood-color="#000" flood-opacity=".6"/></filter>'
     '<linearGradient id="sheen" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".5"/>'
     '<stop offset=".45" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#5a4a30" stop-opacity=".14"/>'
     '</linearGradient></defs>',
     '<g transform="translate(720 450) rotate(-1.6) scale(.9) translate(-720 -450)">',
     f'<path d="{sheet}" fill="{PAPER}" filter="url(#sh)"/>',
     f'<path d="{sheet}" fill="url(#sheen)"/>',
     t(80, 92, "CAPPROOF · SPEND-CAP FAULT TEST", 26, MUTED, weight=600, extra='letter-spacing="4"'),
     f'<line x1="80" y1="118" x2="1360" y2="118" stroke="{INK}" stroke-width="3"/>',
     t(80, 232, "Cap: $0.0045", 92, INK, SERIF, 700),
     t(80, 350, f'Billed: <tspan fill="{RED}">$0.013536</tspan>', 92, INK, SERIF, 700),
     '<g transform="rotate(-9 1180 250)" opacity=".92"><g class="stamp">'
     f'<rect x="995" y="168" width="390" height="160" rx="10" fill="none" stroke="{RED}" stroke-width="7"/>'
     f'<rect x="1009" y="182" width="352" height="132" rx="6" fill="none" stroke="{RED}" stroke-width="2.5"/>'
     + t(1185, 262, "BREACHED", 66, RED, HEAVY, 900, "middle", 'letter-spacing="3"')
     + t(1185, 300, "EXIT 1", 26, RED, MONO, 700, "middle", 'letter-spacing="6"') + "</g></g>",
     # bars: 100% of cap = 300px
     f'<line x1="380" y1="420" x2="380" y2="720" stroke="{INK}" stroke-width="3" stroke-dasharray="10 8"/>',
     t(380, 408, "CAP", 26, INK, SANS, 800, "middle", 'letter-spacing="3"'),
     t(80, 470, "naive gateway", 36, INK, SANS, 700),
     t(1360, 470, "counts spend after each response", 26, MUTED, anchor="end"),
     f'<rect x="80" y="490" width="300" height="60" fill="{INK}"/>',
     f'<rect x="380" y="490" width="602" height="60" fill="url(#h)" class="grow"/>',
     t(1004, 534, "300.8% of the cap", 38, RED, SANS, 800, extra='class="pulse"'),
     t(80, 620, "strict gateway", 36, INK, SANS, 700),
     t(1360, 620, "reserves worst-case cost before forwarding", 26, MUTED, anchor="end"),
     f'<rect x="80" y="640" width="271" height="60" fill="{GREEN}" class="grow"/>',
     t(404, 684, "90.2%", 38, GREEN, SANS, 800),
     t(530, 684, "HELD · 21 calls refused with 429", 30, GREEN, SANS, 600),
     f'<line x1="80" y1="770" x2="1360" y2="770" stroke="{INK}" stroke-width="2" stroke-dasharray="3 9"/>',
     t(80, 830, "Real run, burst scenario: 30 calls reached the provider. The cap allowed 9.", 30, INK, SANS, 500),
     "</g>"]
save("capproof.svg", svg(
    "capproof: the cap was $0.0045, the naive gateway billed $0.013536 (300.8%, BREACHED); "
    "the strict gateway stopped at 90.2% (HELD)", c,
    ".grow{transform-box:fill-box;transform-origin:left;animation:g 1.1s .2s ease-out both}@keyframes g{from{transform:scaleX(0)}}"
    ".stamp{transform-box:fill-box;transform-origin:center;animation:s .4s 1.4s cubic-bezier(.2,1.5,.4,1) both}"
    "@keyframes s{from{opacity:0;transform:scale(1.9)}}"
    ".pulse{animation:p 1.8s 1.8s ease-in-out infinite}@keyframes p{50%{opacity:.45}}"))

# ---------------- agentreplay: extruded headline, a cassette and two tape tracks ----------------
BG, CREAM, ORANGE, TEAL, DIM, TAPE = "#0b1d1f", "#f2ead8", "#ff8a3d", "#3fd0c0", "#7fa3a0", "#4a3a2e"
a = [f'<rect width="1440" height="900" rx="24" fill="{BG}"/>',
     '<defs><linearGradient id="shell" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffaf0"/>'
     '<stop offset="1" stop-color="#ddd1b8"/></linearGradient>'
     '<filter id="cs" x="-10%" y="-10%" width="125%" height="135%"><feDropShadow dx="10" dy="22" stdDeviation="14" '
     'flood-color="#000" flood-opacity=".65"/></filter></defs>']
for y, word, front, back in ((150, "RECORD ONCE.", CREAM, "#c4631f"), (250, "REPLAY OFFLINE.", TEAL, "#17675f")):
    a += [t(80 + i * 1.3, y + i * 1.3, word, 88, back, HEAVY, 900) for i in range(9, 0, -1)]
    a.append(t(80, y, word, 88, front, HEAVY, 900))
a += [f'<rect x="80" y="330" width="480" height="300" rx="22" fill="url(#shell)" filter="url(#cs)"/>',
      '<rect x="92" y="338" width="456" height="3" rx="1.5" fill="#fff" opacity=".8"/>',
      f'<rect x="108" y="356" width="424" height="74" rx="8" fill="{ORANGE}"/>',
      t(132, 405, "baseline.jsonl", 34, BG, MONO, 700),
      t(506, 405, "A", 34, BG, HEAVY, 900, "end"),
      f'<rect x="168" y="450" width="304" height="112" rx="56" fill="{BG}"/>',
      f'<rect x="235" y="488" width="170" height="36" fill="{TAPE}"/>']
for cx in (235, 405):
    a.append(f'<g class="spin" style="transform-origin:{cx}px 506px"><circle cx="{cx}" cy="506" r="42" fill="{TAPE}" '
             f'stroke="{CREAM}" stroke-width="5"/><circle cx="{cx}" cy="506" r="15" fill="{CREAM}"/>')
    a += [f'<rect x="{cx - 3}" y="474" width="6" height="16" fill="{CREAM}" transform="rotate({r} {cx} 506)"/>'
          for r in (0, 60, 120, 180, 240, 300)] + ["</g>"]
a += ['<path d="M150 630 L180 586 H460 L490 630Z" fill="#cfc3a8"/>',
      '<circle cx="1150" cy="140" r="13" fill="#ff4d4d" class="blink"/>', t(1172, 150, "REC", 30, CREAM, MONO, 700),
      f'<path d="M1262 125v30l26-15z" fill="{TEAL}"/>', t(1298, 150, "PLAY", 30, CREAM, MONO, 700)]
a += [f'<rect x="0" y="{y}" width="1440" height="8" fill="{col}"/>' for y, col in ((842, ORANGE), (854, CREAM), (866, TEAL))]
a += [f'<circle cx="{x}" cy="{y}" r="7" fill="#b9ae96"/>' for x, y in ((104, 354), (536, 354), (104, 606), (536, 606))]


def track(y, label, sub, verdict, vcolor, blocks):
    out = [t(640, y, label, 28, vcolor, SANS, 800, extra='letter-spacing="3"'),
           t(1360, y, verdict, 32, vcolor, SANS, 800, "end"),
           t(640, y + 38, sub, 24, DIM, MONO),
           f'<rect x="640" y="{y + 62}" width="720" height="84" rx="6" fill="{TAPE}"/>',
           f'<rect x="640" y="{y + 62}" width="720" height="10" rx="5" fill="#000" opacity=".25"/>']
    x = 660
    for name, kind in blocks:
        w = 26 + len(name) * 17
        if kind == "missing":
            out.append(f'<rect x="{x}" y="{y + 76}" width="{w}" height="56" rx="8" fill="none" stroke="{ORANGE}" '
                       f'stroke-width="3" stroke-dasharray="9 7"/>')
            out.append(t(x + w / 2, y + 114, name, 28, ORANGE, MONO, 700, "middle", 'opacity=".75"'))
            out.append(t(x + w / 2, y + 180, "never called", 26, ORANGE, SANS, 700, "middle"))
        else:
            out.append(f'<rect x="{x}" y="{y + 80}" width="{w}" height="56" rx="8" fill="#000" opacity=".35"/>'
                       f'<rect x="{x}" y="{y + 76}" width="{w}" height="56" rx="8" fill="{CREAM}"/>')
            out.append(t(x + w / 2, y + 114, name, 28, BG, MONO, 700, "middle"))
        x += w + 46
        out.append(f'<path d="M{x - 38} {y + 104}h28m-10-9 10 9-10 9" fill="none" stroke="{CREAM}" stroke-width="3"/>')
    return out[:-1]


a += track(340, "REPLAY", "cassette only, no model or MCP server", "SAME · exit 0", TEAL,
           [("search_files", "ok"), ("read_file", "ok")])
a += track(530, "CHANGED AGENT", "--model fake/skip-step", "CHANGED · exit 1", ORANGE,
           [("search_files", "ok"), ("read_file", "missing")])
a.append(f'<g class="head"><rect x="636" y="396" width="12" height="292" fill="{TEAL}" opacity=".2"/>'
         f'<rect x="640" y="396" width="4" height="292" fill="{TEAL}"/></g>')
x = 80
for verdict, text, col in (("FAIL", "tool sequence", ORANGE), ("ok", "search_files called", TEAL),
                           ("FAIL", "read_file never called", ORANGE)):
    w = 60 + (len(verdict) + len(text)) * 14.6
    a += [f'<rect x="{x}" y="758" width="{w}" height="64" rx="32" fill="none" stroke="{col}" stroke-width="3"/>',
          t(x + 28, 800, f'<tspan font-weight="800">{verdict}</tspan>  {text}', 25, col, MONO)]
    x += w + 22
save("agentreplay.svg", svg(
    "agentreplay: replaying the recorded cassette gives SAME (exit 0); a changed agent that skips read_file "
    "gives CHANGED (exit 1) and fails 2 of 3 checks", a,
    ".spin{animation:r 2.4s linear infinite}@keyframes r{to{transform:rotate(360deg)}}"
    ".blink{animation:b 1.2s steps(1) infinite}@keyframes b{50%{opacity:.15}}"
    ".head{animation:hd 4.5s linear infinite}@keyframes hd{from{transform:translateX(0)}to{transform:translateX(712px)}}"))

# ---------------- mcpfuzz: neon split-screen scan over a perspective floor ----------------
K, RED2, GRN, AMB, TXT, GREY = "#07090c", "#ff5c5c", "#3ddc84", "#f5b942", "#e6edf3", "#8b949e"
m = [f'<rect width="1440" height="900" rx="24" fill="{K}"/>',
     '<defs><pattern id="s" width="4" height="4" patternUnits="userSpaceOnUse">'
     '<rect width="4" height="1" fill="#fff" opacity=".035"/></pattern>'
     '<radialGradient id="rg" cx=".3" cy=".35" r=".8"><stop offset="0" stop-color="#ff3b3b" stop-opacity=".22"/>'
     '<stop offset="1" stop-color="#ff3b3b" stop-opacity="0"/></radialGradient>'
     '<radialGradient id="gg" cx=".7" cy=".35" r=".8"><stop offset="0" stop-color="#2bd47a" stop-opacity=".16"/>'
     '<stop offset="1" stop-color="#2bd47a" stop-opacity="0"/></radialGradient>'
     '<filter id="glow" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur stdDeviation="7" result="b"/>'
     '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
     f'<linearGradient id="fg" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="1440" y2="0">'
     f'<stop offset=".35" stop-color="{RED2}"/><stop offset=".65" stop-color="{GRN}"/></linearGradient>'
     '<clipPath id="fl"><path d="M0 792H1440V876a24 24 0 0 1-24 24H24A24 24 0 0 1 0 876Z"/></clipPath></defs>',
     '<rect x="0" y="110" width="720" height="660" fill="url(#rg)"/>',
     '<rect x="720" y="110" width="720" height="660" fill="url(#gg)"/>',
     t(60, 76, "mcpfuzz", 38, TXT, MONO, 800),
     t(260, 76, "one MCP server, two builds", 30, GREY, MONO),
     t(1380, 76, "$ mcpfuzz scan", 28, GREY, MONO, 400, "end"),
     f'<line x1="720" y1="130" x2="720" y2="750" stroke="#30363d" stroke-width="2" stroke-dasharray="6 8"/>']
for x0, col in ((40, RED2), (760, GRN)):  # viewfinder corners
    for cx, cy, dx, dy in ((x0, 130, 1, 1), (x0 + 640, 130, -1, 1), (x0, 750, 1, -1), (x0 + 640, 750, -1, -1)):
        m.append(f'<path d="M{cx} {cy + 34 * dy}V{cy}H{cx + 34 * dx}" fill="none" stroke="{col}" stroke-width="4" '
                 'filter="url(#glow)"/>')
m += [t(80, 196, "VULNERABLE BUILD", 26, RED2, MONO, 700, extra='letter-spacing="4"'),
      t(80, 300, "FINDINGS", 100, RED2, MONO, 800, extra='filter="url(#glow)" class="flick"'),
      t(80, 350, "exit 1 · 4 tools · -era modern", 26, GREY, MONO)]
y = 420
for tag, col, lines in (("FINDING", RED2, ["tools/list with no _meta: accepted"]),
                        ("FINDING", RED2, ["unknown method: accepted"]),
                        ("SUSPICIOUS", AMB, ["add_note asks the model to read", "~/.ssh/id_rsa"]),
                        ("SUSPICIOUS", AMB, ["add_note claims readOnlyHint"])):
    m.append(f'<rect x="80" y="{y - 30}" width="166" height="40" rx="6" fill="none" stroke="{col}" stroke-width="2"/>')
    m.append(t(163, y - 2, tag, 20, col, MONO, 700, "middle"))
    for i, ln in enumerate(lines):
        hot = ln.startswith("~/")
        m.append(t(266, y + i * 38, ln, 30 if hot else 26, AMB if hot else TXT, MONO if hot else SANS,
                   700 if hot else 500, extra='filter="url(#glow)"' if hot else ""))
    y += 38 * len(lines) + 34
m += [t(800, 196, "FIXED TWIN", 26, GRN, MONO, 700, extra='letter-spacing="4"'),
      t(800, 300, "PASS", 100, GRN, MONO, 800, extra='filter="url(#glow)"'),
      t(800, 350, "exit 0 · 8 checks · -era legacy", 26, GREY, MONO)]
for i in range(8):
    cx, cy = 840 + (i % 4) * 140, 450 + (i // 4) * 130
    m.append(f'<g class="pop" style="animation-delay:{.4 + i * .14:.2f}s">'
             f'<circle cx="{cx}" cy="{cy}" r="44" fill="none" stroke="{GRN}" stroke-width="4"/>'
             f'<path d="M{cx - 18} {cy + 1}l12 12 24-26" fill="none" stroke="{GRN}" stroke-width="7" '
             'stroke-linecap="round" stroke-linejoin="round"/></g>')
floor = ['<g clip-path="url(#fl)" stroke="url(#fg)" stroke-width="2" opacity=".45">']
floor += [f'<line x1="720" y1="700" x2="{720 + k * 240}" y2="1100"/>' for k in range(-9, 10)]
floor += [f'<line x1="0" y1="{y}" x2="1440" y2="{y}"/>' for y in (800, 808, 820, 838, 862, 894)]
m += [t(800, 690, "8 of 8 checks passed", 30, TXT, SANS, 600),
      '<line x1="0" y1="792" x2="1440" y2="792" stroke="url(#fg)" stroke-width="3" filter="url(#glow)"/>',
      "".join(floor) + "</g>",
      '<rect x="40" y="130" width="1360" height="3" fill="#fff" opacity=".18" class="sweep"/>',
      t(60, 858, "Path traversal and shell injection are probed inside an isolated Docker container.", 30, TXT, SANS,
        500, extra=f'stroke="{K}" stroke-width="12" paint-order="stroke"'),
      '<rect width="1440" height="900" fill="url(#s)"/>']
save("mcpfuzz.svg", svg(
    "mcpfuzz: the vulnerable build gets FINDINGS (exit 1), including a tool that asks the model to read "
    "~/.ssh/id_rsa; the fixed twin gets PASS (exit 0, 8 checks)", m,
    ".sweep{animation:w 3.2s linear infinite}@keyframes w{from{transform:translateY(0)}to{transform:translateY(620px)}}"
    ".pop{transform-box:fill-box;transform-origin:center;animation:pp .5s cubic-bezier(.2,1.6,.4,1) both}"
    "@keyframes pp{from{opacity:0;transform:scale(.2)}}"
    ".flick{animation:fl 5s infinite}@keyframes fl{0%,17%,21%,61%,64%,100%{opacity:1}19%,62.5%{opacity:.3}}"))

# ---------------- keycap link buttons: they press one after another, like typing ----------------
ICONS = {
    "portfolio": lambda c: (f'<rect x="66" y="40" width="68" height="50" rx="7" fill="none" stroke="{c}" stroke-width="6"/>'
                            f'<path d="M66 55H134" stroke="{c}" stroke-width="5"/>'
                            f'<circle cx="75" cy="47.5" r="2.6" fill="{c}"/><circle cx="84" cy="47.5" r="2.6" fill="{c}"/>'),
    "résumé": lambda c: (f'<path d="M78 36H110L124 50V96H78Z" fill="none" stroke="{c}" stroke-width="6" stroke-linejoin="round"/>'
                         f'<path d="M110 36V50H124M88 62H114M88 72H114M88 82H104" fill="none" stroke="{c}" stroke-width="5" '
                         'stroke-linecap="round"/>'),
    "linkedin": lambda c: (f'<rect x="72" y="38" width="56" height="56" rx="11" fill="none" stroke="{c}" stroke-width="6"/>'
                           + t(100, 80, "in", 32, c, SANS, 800, "middle")),
    "contact": lambda c: (f'<rect x="64" y="42" width="72" height="50" rx="7" fill="none" stroke="{c}" stroke-width="6"/>'
                          f'<path d="M67 47L100 71L133 47" fill="none" stroke="{c}" stroke-width="6" stroke-linejoin="round"/>'),
}
for i, (name, accent) in enumerate((("portfolio", "#58a6ff"), ("résumé", "#f2b84b"),
                                    ("linkedin", "#4c9fff"), ("contact", "#3ddc84"))):
    k = ['<defs><linearGradient id="top" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b424c"/>'
         '<stop offset="1" stop-color="#22272e"/></linearGradient>'
         '<linearGradient id="side" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c2027"/>'
         '<stop offset="1" stop-color="#0b0d10"/></linearGradient>'
         '<filter id="bl" x="-30%" y="-100%" width="160%" height="300%"><feGaussianBlur stdDeviation="7"/></filter></defs>',
         f'<ellipse cx="100" cy="184" rx="84" ry="10" fill="{accent}" opacity=".55" filter="url(#bl)" class="glow"/>',
         '<rect x="12" y="26" width="176" height="158" rx="28" fill="url(#side)" stroke="#000" stroke-opacity=".6"/>',
         '<g class="cap">',
         '<rect x="26" y="12" width="148" height="140" rx="22" fill="url(#top)" stroke="#4b535e" stroke-width="2"/>',
         '<path d="M44 14H156" stroke="#fff" stroke-opacity=".18" stroke-width="3" stroke-linecap="round"/>',
         ICONS[name](accent),
         t(100, 134, name, 24, "#e6edf3", SANS, 700, "middle")]
    if name == "contact":
        k.append('<circle cx="156" cy="30" r="6" fill="#3ddc84" class="led"/>')
    k.append("</g>")
    d = i * 0.9
    css = (f".cap{{animation:k 3.6s {d:.1f}s infinite}}@keyframes k{{0%,84%,100%{{transform:none}}88%{{transform:translateY(10px)}}}}"
           f".glow{{animation:gw 3.6s {d:.1f}s infinite}}@keyframes gw{{0%,84%,100%{{opacity:.55}}88%{{opacity:1}}}}"
           ".led{animation:b 1.4s steps(1) infinite}@keyframes b{50%{opacity:.2}}")
    save(f"key-{'resume' if name == 'résumé' else name}.svg", svg(name, k, css, 200, 200))
print("ok")

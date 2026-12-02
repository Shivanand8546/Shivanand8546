"""MIDNIGHT theme: pure dark, monochrome, animated SVGs for a GitHub profile README.
Run: python tools/generate_assets.py   (writes into ./assets)"""
import math, os, html, base64

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
os.makedirs(OUT, exist_ok=True)

SANS = "'Segoe UI','Helvetica Neue',Arial,sans-serif"
SERIF = "'Playfair Display','Cormorant Garamond',Georgia,'Times New Roman',serif"
MONO = "'JetBrains Mono','Fira Code',Consolas,'DejaVu Sans Mono',monospace"
BG, PANEL, PANEL2 = "#0d1117", "#161b22", "#1c2128"
LINE, TXT, DIM, FAINT = "#30363d", "#e6edf3", "#8b949e", "#484f58"
C1, C2, C3 = "#e6edf3", "#8b949e", "#c9d1d9"   # white, grey, light grey (monochrome)
ACCENT = "#4493f8"   # single blue accent (GitHub link blue) on the navy base
esc = html.escape
SPLINE = ".45 0 .55 1"


def save(name, s):
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(s)


def svg(W, H, defs, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<defs>{defs}</defs>{body}</svg>')


def lg(i, c1=C1, c2=C2, x1=0, x2=1, y1=0, y2=0, units=""):
    return (f'<linearGradient id="{i}" x1="{x1}" x2="{x2}" y1="{y1}" y2="{y2}"{units}>'
            f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>')


def spline_vals(vals, dur, extra=""):
    n = len(vals)
    kt = ";".join(f"{i/(n-1):.3f}" for i in range(n))
    ks = ";".join([SPLINE] * (n - 1))
    return (f'dur="{dur}s" repeatCount="indefinite" calcMode="spline" keyTimes="{kt}" keySplines="{ks}" '
            f'values="{";".join(vals)}" {extra}')


# ------------------------------------------------------------------ HERO
def hero():
    W, H = 850, 440
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "emblem.png"), "rb") as fh:
        b64 = base64.b64encode(fh.read()).decode()
    ew, eh = 640, 221
    ex, ey = (W - ew) // 2, 66

    # drifting fog (very slow, monochrome)
    fog = "".join(
        f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#fff" opacity="{o}" filter="url(#fb)">'
        f'<animateTransform attributeName="transform" type="translate" {spline_vals(["0 0", f"{dx} 0", "0 0"], d)}/></ellipse>'
        for cx, cy, rx, ry, o, d, dx in [(180, 300, 260, 50, .05, 26, 90), (660, 330, 300, 60, .045, 30, -110), (430, 120, 330, 45, .04, 34, 70)])

    # rising dust particles
    dust = ""
    for k in range(18):
        x = 40 + (k * 47) % 770
        y0 = 330 + (k * 29) % 90
        r = .8 + (k % 3) * .45
        dur = 9 + (k % 5) * 2
        b = (k * .9) % 9
        dust += (f'<circle cx="{x}" cy="{y0}" r="{r:.2f}" fill="#fff" opacity="0">'
                 f'<animate attributeName="cy" values="{y0};{y0-190}" dur="{dur}s" begin="{b:.1f}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="opacity" values="0;.5;.5;0" keyTimes="0;.2;.7;1" dur="{dur}s" begin="{b:.1f}s" repeatCount="indefinite"/></circle>')

    # rotating role line (fade + slide, no blinking)
    roles = ["FULL STACK DEVELOPER", "DEVOPS &amp; CLOUD LEARNER", "COMPUTER VISION ENTHUSIAST"]
    rl = "".join(
        f'<g opacity="0"><animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;.08;.30;.38;1" dur="9s" begin="{1.8+i*3}s" repeatCount="indefinite"/>'
        f'<animateTransform attributeName="transform" type="translate" values="0 10;0 0;0 0;0 -10;0 -10" keyTimes="0;.08;.30;.38;1" dur="9s" begin="{1.8+i*3}s" repeatCount="indefinite"/>'
        f'<text x="425" y="378" text-anchor="middle" font-family="{SANS}" font-size="14" letter-spacing="6" fill="{DIM}">{t}</text></g>'
        for i, t in enumerate(roles))

    c = 18  # corner marks
    corners = (f'<path d="M30,{30+c} V30 H{30+c} M{W-30-c},30 H{W-30} V{30+c} M30,{H-30-c} V{H-30} H{30+c} M{W-30-c},{H-30} H{W-30} V{H-30-c}" '
               f'fill="none" stroke="#30363d" stroke-width="1.2"/>')

    defs = (
        f'<mask id="em" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="#000"/>'
        f'<image href="data:image/png;base64,{b64}" x="{ex}" y="{ey}" width="{ew}" height="{eh}"/></mask>'

        '<filter id="fb" x="-30%" y="-100%" width="160%" height="300%"><feGaussianBlur stdDeviation="34"/></filter>'
        '<filter id="eh" x="-10%" y="-20%" width="120%" height="140%"><feGaussianBlur stdDeviation="12"/></filter>'
        '<linearGradient id="ec" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#d8d8d8"/><stop offset="1" stop-color="#6a6a6a"/></linearGradient>'
        '<linearGradient id="beam" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".95"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
        '<radialGradient id="spot" cx="425" cy="180" r="300" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff" stop-opacity=".09"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="vg" cx=".5" cy=".5" r=".75"><stop offset=".45" stop-color="#0d1117" stop-opacity="0"/><stop offset="1" stop-color="#0d1117" stop-opacity=".95"/></radialGradient>'
        '<linearGradient id="ng" gradientUnits="userSpaceOnUse" x1="105" x2="745" y1="0" y2="0" spreadMethod="reflect"><stop offset="0" stop-color="#ffffff"/><stop offset=".5" stop-color="#a8a8a8"/><stop offset="1" stop-color="#ffffff"/>'
        '<animateTransform attributeName="gradientTransform" type="translate" values="-260 0;260 0;-260 0" dur="8s" repeatCount="indefinite"/></linearGradient>'
        '<clipPath id="nc"><rect x="90" y="270" width="0" height="70"><animate attributeName="width" values="0;670" dur="1.7s" begin=".5s" fill="freeze"/></rect></clipPath>'
        '<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#fff" stroke-opacity=".03"/></pattern>')

    body = f'''<rect width="{W}" height="{H}" fill="#0d1117"/>
<rect width="{W}" height="{H}" fill="url(#grid)"/>
<rect width="{W}" height="{H}" fill="url(#spot)"/>
{fog}
<g><animateTransform attributeName="transform" type="translate" {spline_vals(["0 0", "0 -6", "0 0"], 10)}/>
<g opacity="0"><animate attributeName="opacity" values="0;1" dur="2.4s" begin=".2s" fill="freeze"/>
<rect width="{W}" height="{H}" fill="#fff" opacity=".10" mask="url(#em)" filter="url(#eh)"/>
<rect width="{W}" height="{H}" fill="url(#ec)" opacity=".30" mask="url(#em)"/>
<g mask="url(#em)"><rect x="-260" y="0" width="170" height="{H}" fill="url(#beam)" opacity=".9" transform="skewX(-20)">
<animate attributeName="x" values="-260;1000;1000" keyTimes="0;.42;1" dur="8s" begin="2.4s" repeatCount="indefinite"/></rect></g></g></g>
{dust}
<rect width="{W}" height="{H}" fill="url(#vg)"/>
{corners}
<circle cx="38" cy="46" r="3" fill="#4493f8"/>
<text x="50" y="50" font-family="{MONO}" font-size="10" letter-spacing="3" fill="{DIM}">OPEN TO COLLABORATION</text>
<text x="{W-38}" y="50" text-anchor="end" font-family="{MONO}" font-size="10" letter-spacing="3" fill="{FAINT}">SHIVANANDSHUKLA.ME</text>
<text x="425" y="322" text-anchor="middle" font-family="{SERIF}" font-size="42" letter-spacing="12" fill="url(#ng)" clip-path="url(#nc)" textLength="640" lengthAdjust="spacing">SHIVANAND SHUKLA</text>
<g opacity="0"><animate attributeName="opacity" values="0;1" dur=".8s" begin="1.9s" fill="freeze"/>
<line x1="425" y1="344" x2="425" y2="344" stroke="#e6edf3" stroke-opacity=".5" stroke-width="1.2"><animate attributeName="x1" values="425;300" dur="1.2s" begin="1.9s" fill="freeze"/><animate attributeName="x2" values="425;550" dur="1.2s" begin="1.9s" fill="freeze"/></line>
<rect x="422" y="341" width="6" height="6" fill="none" stroke="#e6edf3" stroke-opacity=".7" transform="rotate(45 425 344)"/></g>
{rl}
<text x="425" y="{H-20}" text-anchor="middle" font-family="{MONO}" font-size="10" letter-spacing="3" fill="{FAINT}" opacity="0">4 PROJECTS  ·  8 CREDENTIALS  ·  18 TECHNOLOGIES<animate attributeName="opacity" values="0;1" dur="1s" begin="2.6s" fill="freeze"/></text>'''
    save("hero.svg", svg(W, H, defs, body))


# ------------------------------------------------------------------ TICKER
def ticker():
    W, H = 850, 44
    items = ["OPEN TO COLLABORATION", "BUILDING DENTAL X-RAY AI · YOLOv11 + SAM", "LEARNING KUBERNETES & AWS",
             "CI/CD WITH DOCKER + JENKINS", "PRACTISING DSA DAILY", "FRONT END TO CONTAINER"]
    cw, gap, x, els = 7.7, 56, 0, []
    for t in items:
        w = len(t) * cw
        els.append((x, w, t))
        x += w + gap
    setw = x
    copies = math.ceil(W / setw) + 1
    g = "".join(
        f'<g transform="translate({px + c*setw:.0f} 0)"><text x="0" y="27" font-family="{MONO}" font-size="12" letter-spacing="1.5" fill="{DIM}" textLength="{w:.0f}" lengthAdjust="spacing">{esc(t)}</text>'
        f'<circle cx="{w+gap/2:.0f}" cy="22" r="3" fill="{ACCENT if i%2==0 else C2}"/></g>'
        for c in range(copies) for i, (px, w, t) in enumerate(els))
    defs = ('<linearGradient id="f"><stop offset="0" stop-color="#000"/><stop offset=".08" stop-color="#fff"/><stop offset=".92" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>'
            f'<mask id="m"><rect width="{W}" height="{H}" fill="url(#f)"/></mask>' + lg("ln", C1, C2))
    body = (f'<rect width="{W}" height="{H}" fill="{BG}"/>'
            f'<rect y="0" width="{W}" height="1" fill="url(#ln)" opacity=".5"/><rect y="{H-1}" width="{W}" height="1" fill="url(#ln)" opacity=".5"/>'
            f'<g mask="url(#m)"><g>{g}<animateTransform attributeName="transform" type="translate" from="0 0" to="-{setw:.0f} 0" dur="{setw/50:.1f}s" repeatCount="indefinite"/></g></g>')
    save("ticker.svg", svg(W, H, defs, body))


# ------------------------------------------------------------------ SECTION TITLES
def title(name, idx, text):
    W, H = 850, 64
    tw = len(text) * 18
    ex = 56 + tw + 18
    defs = (lg("g", C1, C2, 0, 1, 0, 1) +
            f'<linearGradient id="tr"><stop offset="0" stop-color="{C1}" stop-opacity="0"/><stop offset=".5" stop-color="{C1}"/><stop offset="1" stop-color="{C2}" stop-opacity="0"/></linearGradient>')
    body = (f'<rect width="{W}" height="{H}" fill="{BG}"/>'
            f'<rect x="0" y="12" width="40" height="40" rx="11" fill="url(#g)"/>'
            f'<text x="20" y="38" text-anchor="middle" font-family="{MONO}" font-size="15" font-weight="700" fill="{BG}">{idx}</text>'
            f'<text x="56" y="40" font-family="{SERIF}" font-size="22" font-weight="600" letter-spacing="3" fill="{TXT}" textLength="{tw}" lengthAdjust="spacing">{esc(text)}</text>'
            f'<line x1="{ex}" y1="32" x2="{W-20}" y2="32" stroke="{LINE}" stroke-width="2"/>'
            f'<rect x="{ex}" y="31" width="90" height="2" fill="url(#tr)"><animate attributeName="x" values="{ex-90};{W-20}" dur="3.4s" repeatCount="indefinite"/></rect>'
            f'<circle cx="{W-12}" cy="32" r="4" fill="{ACCENT}"><animate attributeName="opacity" values="1;.2;1" dur="1.6s" repeatCount="indefinite"/></circle>')
    save(name, svg(W, H, defs, body))


# ------------------------------------------------------------------ ABOUT (dental X-ray detection scene)
def about():
    W, H = 850, 360

    def fade(begin, dy=10):
        return (f'<animate attributeName="opacity" values="0;1" dur=".9s" begin="{begin}s" fill="freeze"/>'
                f'<animateTransform attributeName="transform" type="translate" values="0 {dy};0 0" dur=".9s" begin="{begin}s" fill="freeze"/>')

    para = ["Computer Science student focused on full stack development,",
            "DevOps and computer vision. I take projects from a React front end",
            "and an API to a trained model and a deployed container."]
    pt = "".join(
        f'<text x="425" y="{160+i*26}" text-anchor="middle" font-family="{SANS}" font-size="15.5" fill="#b1bac4" opacity="0">{esc(l)}{fade(1.2+i*.3)}</text>'
        for i, l in enumerate(para))

    cols = [("NOW", "Dental X-ray AI", "YOLOv11 + SAM"), ("NEXT", "Kubernetes", "AWS architecture"),
            ("FOCUS", "Full stack · DevOps", "Computer vision")]
    cw, gap = 240, 30
    x0 = (W - (3 * cw + 2 * gap)) // 2
    cc = ""
    for i, (k, a, b) in enumerate(cols):
        x = x0 + i * (cw + gap)
        d = 1.8 + i * .35
        cc += (f'<line x1="{x}" y1="258" x2="{x}" y2="258" stroke="{TXT}" stroke-opacity=".55" stroke-width="1.2">'
               f'<animate attributeName="x2" values="{x};{x+cw}" dur="1.1s" begin="{d}s" fill="freeze"/></line>'
               f'<g opacity="0">{fade(d + .3)}'
               f'<text x="{x}" y="288" font-family="{MONO}" font-size="10.5" letter-spacing="4" fill="{FAINT}">{k}</text>'
               f'<text x="{x}" y="318" font-family="{SERIF}" font-size="21" font-weight="600" fill="{TXT}">{esc(a)}</text>'
               f'<text x="{x}" y="340" font-family="{SANS}" font-size="13" fill="{DIM}">{esc(b)}</text></g>')

    dust = ""
    for k in range(10):
        x = 50 + (k * 83) % 750
        y0 = 300 + (k * 17) % 50
        dur = 10 + (k % 4) * 2
        b = (k * 1.1) % 8
        dust += (f'<circle cx="{x}" cy="{y0}" r="{.8+(k%3)*.4:.2f}" fill="#fff" opacity="0">'
                 f'<animate attributeName="cy" values="{y0};{y0-250}" dur="{dur}s" begin="{b:.1f}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="opacity" values="0;.4;.4;0" keyTimes="0;.2;.7;1" dur="{dur}s" begin="{b:.1f}s" repeatCount="indefinite"/></circle>')

    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "emblem.png"), "rb") as fh:
        b64 = base64.b64encode(fh.read()).decode()
    ew, eh = 700, 242
    ex, ey = (W - ew) // 2, 22
    emb_defs = (f'<mask id="em" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="#000"/>'
                f'<image href="data:image/png;base64,{b64}" x="{ex}" y="{ey}" width="{ew}" height="{eh}" filter="url(#soft)"/></mask>'
                '<filter id="soft" x="-2%" y="-2%" width="104%" height="104%"><feGaussianBlur stdDeviation="1.1"/></filter>'
                # radial vignette: logo dissolves into the page on every side (no hard top/side cut)
                '<radialGradient id="vg" gradientUnits="userSpaceOnUse" cx="425" cy="150" r="330" gradientTransform="translate(425 150) scale(1.12 .78) translate(-425 -150)">'
                '<stop offset="0" stop-color="#fff"/><stop offset=".45" stop-color="#fff" stop-opacity=".85"/><stop offset=".8" stop-color="#fff" stop-opacity=".25"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
                '<mask id="vm" maskUnits="userSpaceOnUse" x="0" y="0" width="850" height="360"><rect width="850" height="360" fill="url(#vg)"/></mask>'
                # extra vertical fade: top flat edge + bottom into the columns
                '<linearGradient id="vy" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".28" stop-color="#fff"/><stop offset=".62" stop-color="#fff"/><stop offset=".78" stop-color="#fff" stop-opacity="0"/></linearGradient>'
                '<mask id="vym" maskUnits="userSpaceOnUse" x="0" y="0" width="850" height="360"><rect width="850" height="360" fill="url(#vy)"/></mask>'
                # dark scrim so text stays crisp over the speckles
                '<radialGradient id="scrim" cx="425" cy="150" r="260" gradientUnits="userSpaceOnUse" gradientTransform="translate(425 150) scale(1.5 .62) translate(-425 -150)">'
                '<stop offset="0" stop-color="#0d1117" stop-opacity=".6"/><stop offset=".6" stop-color="#0d1117" stop-opacity=".3"/><stop offset="1" stop-color="#0d1117" stop-opacity="0"/></radialGradient>'
                '<filter id="eh" x="-10%" y="-20%" width="120%" height="140%"><feGaussianBlur stdDeviation="12"/></filter>'
                '<linearGradient id="ec" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#d8d8d8"/><stop offset="1" stop-color="#6a6a6a"/></linearGradient>'
                '<linearGradient id="beam" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".95"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>')
    emblem = (f'<g><animateTransform attributeName="transform" type="translate" {spline_vals(["0 0", "0 -5", "0 0"], 10)}/>'
              f'<g opacity="0" mask="url(#vm)"><animate attributeName="opacity" values="0;1" dur="2.4s" begin=".2s" fill="freeze"/><g mask="url(#vym)">'
              f'<rect width="{W}" height="{H}" fill="#fff" opacity=".10" mask="url(#em)" filter="url(#eh)"/>'
              f'<rect width="{W}" height="{H}" fill="url(#ec)" opacity=".15" mask="url(#em)"/>'
              f'<g mask="url(#em)"><rect x="-260" y="0" width="170" height="{H}" fill="url(#beam)" opacity=".32" transform="skewX(-20)">'
              f'<animate attributeName="x" values="-260;1000;1000" keyTimes="0;.42;1" dur="9s" begin="2.4s" repeatCount="indefinite"/></rect></g></g></g></g>')

    defs = (emb_defs + '<linearGradient id="hg" gradientUnits="userSpaceOnUse" x1="150" x2="700" y1="0" y2="0" spreadMethod="reflect"><stop offset="0" stop-color="#ffffff"/><stop offset=".5" stop-color="#a8a8a8"/><stop offset="1" stop-color="#ffffff"/>'
            '<animateTransform attributeName="gradientTransform" type="translate" values="-220 0;220 0;-220 0" dur="8s" repeatCount="indefinite"/></linearGradient>'
            '<clipPath id="hc"><rect x="0" y="50" width="0" height="70"><animate attributeName="width" values="0;850" dur="1.5s" begin=".3s" fill="freeze"/></rect></clipPath>'
            '<radialGradient id="sp" cx="425" cy="175" r="300" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff" stop-opacity=".06"/><stop offset=".6" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>')
    body = (f'<rect width="{W}" height="{H}" fill="{BG}"/><rect width="{W}" height="{H}" fill="url(#sp)"/>{emblem}<rect width="{W}" height="{H}" fill="url(#scrim)"/>{dust}'
            f'<text x="425" y="98" text-anchor="middle" font-family="{SERIF}" font-size="40" font-weight="600" letter-spacing="1" fill="url(#hg)" clip-path="url(#hc)">Building software, end to end.</text>'
            f'<g opacity="0"><animate attributeName="opacity" values="0;1" dur=".6s" begin="1.2s" fill="freeze"/>'
            f'<line x1="425" y1="122" x2="425" y2="122" stroke="{TXT}" stroke-opacity=".5" stroke-width="1.2"><animate attributeName="x1" values="425;365" dur="1s" begin="1.2s" fill="freeze"/><animate attributeName="x2" values="425;485" dur="1s" begin="1.2s" fill="freeze"/></line>'
            f'<rect x="422" y="119" width="6" height="6" fill="none" stroke="{TXT}" stroke-opacity=".7" transform="rotate(45 425 122)"/></g>'
            f'{pt}{cc}')
    save("about.svg", svg(W, H, defs, body))


# ------------------------------------------------------------------ STACK (pipeline + chips)
def stack():
    W, H = 850, 336
    nodes = [("</>", "CODE", "React · Node.js"), ("CI", "BUILD", "Jenkins · Git"), ("[ ]", "PACKAGE", "Docker"),
             ("K8s", "ORCHESTRATE", "Kubernetes"), ("AWS", "DEPLOY", "AWS · Linux")]
    xs = [85 + i * 170 for i in range(5)]
    ny = 62
    seg = ""
    for i in range(4):
        seg += f'<line x1="{xs[i]+40}" y1="{ny}" x2="{xs[i+1]-40}" y2="{ny}" stroke="{LINE}" stroke-width="2" stroke-dasharray="4 5"/>'
    nd = ""
    D = 6.0
    for i, (g_, lab, sub) in enumerate(nodes):
        a = max(i * .2, .001)
        kt = f"0;{a:.3f};{a+.1:.3f};1"
        nd += (f'<g><rect x="{xs[i]-36}" y="{ny-36}" width="72" height="72" rx="18" fill="{PANEL}" stroke="{C1}" stroke-opacity=".3">'
               f'<animate attributeName="stroke-opacity" values=".3;1;.3;.3" keyTimes="{kt}" dur="{D}s" repeatCount="indefinite"/></rect>'
               f'<text x="{xs[i]}" y="{ny+6}" text-anchor="middle" font-family="{MONO}" font-size="17" font-weight="700" fill="{TXT}">{esc(g_)}</text>'
               f'<text x="{xs[i]}" y="{ny+58}" text-anchor="middle" font-family="{MONO}" font-size="11" letter-spacing="3" fill="{C1}">{lab}</text>'
               f'<text x="{xs[i]}" y="{ny+76}" text-anchor="middle" font-family="{SANS}" font-size="12.5" fill="{DIM}">{esc(sub)}</text></g>')
    packet = (f'<g><circle r="9" cy="{ny}" fill="{ACCENT}" opacity=".25"/><circle r="4" cy="{ny}" fill="{ACCENT}"/>'
              f'<animateTransform attributeName="transform" type="translate" values="{xs[0]} 0;{xs[4]} 0;{xs[4]} 0" keyTimes="0;.8;1" dur="{D}s" repeatCount="indefinite"/>'
              f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.79;.8;1" dur="{D}s" repeatCount="indefinite"/></g>')

    rows = [("WEB", ["React", "Node.js", "Express", "MongoDB", "Django", "Flask"]),
            ("DEVOPS & CLOUD", ["Docker", "Jenkins", "Kubernetes", "AWS", "Linux", "Git"]),
            ("AI & FOUNDATIONS", ["Python", "YOLOv11", "Computer Vision", "Java", "DSA", "SQLite"])]
    ch, k = "", 0
    for r, (label, items) in enumerate(rows):
        y = 190 + r * 48
        ch += (f'<rect x="0" y="{y+6}" width="3" height="16" rx="1.5" fill="url(#g)"/>'
               f'<text x="14" y="{y+19}" font-family="{MONO}" font-size="11" letter-spacing="3" fill="{DIM}">{esc(label)}</text>')
        x = 196
        for t in items:
            w = len(t) * 7.4 + 30
            a = k * .5 / 10
            kt = f"0;{a+.001:.3f};{a+.04:.3f};{a+.10:.3f};1"
            ch += (f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="30" rx="15" fill="#fff" fill-opacity=".025" stroke="{LINE}">'
                   f'<animate attributeName="stroke" values="{LINE};{LINE};{ACCENT};{LINE};{LINE}" keyTimes="{kt}" dur="10s" repeatCount="indefinite"/></rect>'
                   f'<text x="{x+w/2:.0f}" y="{y+19.5}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{TXT}">{esc(t)}</text>')
            x += w + 10
            k += 1
        if r < 2:
            ch += f'<line x1="0" y1="{y+40}" x2="{W}" y2="{y+40}" stroke="{LINE}" stroke-opacity=".6"/>'
    div = f'<line x1="0" y1="166" x2="{W}" y2="166" stroke="{LINE}"/>'
    defs = lg("g", C1, C2, 0, 0, 0, 1)
    save("stack.svg", svg(W, H, defs, f'<rect width="{W}" height="{H}" fill="{BG}"/>{seg}{nd}{packet}{div}{ch}'))


# ------------------------------------------------------------------ PROJECT CARDS
def project(name, num, status, title_, desc, tags, kind, idx):
    W, H = 412, 232
    col = {"live": C3, "progress": ACCENT, "shipped": C2}[kind]
    pw_ = len(status) * 7.8 + 44
    dl = "".join(f'<text x="28" y="{134+i*21}" font-family="{SANS}" font-size="13.5" fill="{DIM}">{esc(l)}</text>' for i, l in enumerate(desc))
    tg, x = "", 28
    for t in tags:
        w = len(t) * 6.8 + 20
        tg += (f'<rect x="{x:.0f}" y="178" width="{w:.0f}" height="24" rx="12" fill="#fff" fill-opacity=".03" stroke="{LINE}"/>'
               f'<text x="{x+w/2:.0f}" y="194" text-anchor="middle" font-family="{MONO}" font-size="10.5" fill="{TXT}" fill-opacity=".85">{esc(t)}</text>')
        x += w + 8
    pulse = (f'<animate attributeName="opacity" values="1;.2;1" dur="1.3s" repeatCount="indefinite"/>' if kind != "shipped" else "")
    defs = (lg("g", C1, C2, 0, 1, 0, 1) + lg("pg", PANEL2, PANEL, 0, 0, 0, 1) +
            f'<radialGradient id="gl" cx=".9" cy=".05" r=".7"><stop offset="0" stop-color="{col}" stop-opacity=".22"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient>')
    body = f'''<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="url(#pg)" stroke="{LINE}"/>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="url(#gl)"/>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="15.5" fill="none" stroke="url(#g)" stroke-width="1.6" pathLength="1000" stroke-dasharray="90 910">
<animate attributeName="stroke-dashoffset" from="0" to="-1000" dur="5.5s" begin="{idx*.7:.1f}s" repeatCount="indefinite"/></rect>
<rect x="28" y="24" width="{pw_:.0f}" height="26" rx="13" fill="{col}" fill-opacity=".1" stroke="{col}" stroke-opacity=".4"/>
<circle cx="43" cy="37" r="3.5" fill="{col}">{pulse}</circle>
<text x="55" y="41" font-family="{MONO}" font-size="10.5" letter-spacing="2" fill="{col}">{status}</text>
<text x="{W-24}" y="74" text-anchor="end" font-family="{SANS}" font-size="62" font-weight="800" fill="none" stroke="#30363d" stroke-width="1.3">{num}</text>
<text x="28" y="104" font-family="{SANS}" font-size="22" font-weight="700" fill="{TXT}">{esc(title_)}</text>
{dl}{tg}
<g transform="translate({W-40} 142)"><circle r="17" fill="none" stroke="{LINE}"/>
<path d="M-6,0 H6 M2,-4.5 L6.5,0 L2,4.5" fill="none" stroke="{TXT}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">
<animateTransform attributeName="transform" type="translate" values="-1 0;2 0;-1 0" dur="1.6s" repeatCount="indefinite"/></path></g>'''
    save(name, svg(W, H, defs, body))


# ------------------------------------------------------------------ CREDENTIALS (network-path layout)
def credentials():
    lanes = [
        ("Networking", "Cisco, 3 courses",
         [("CISCO CCNA 1", ["Introduction to Networks"]),
          ("CISCO CCNA 2", ["Switching, Routing", "& Wireless"]),
          ("CISCO CCNA 3", ["Enterprise Networking", "& Security"])]),
        ("Cloud", "AWS, 3 certifications",
         [("AWS CERTIFIED", ["Cloud Practitioner"]),
          ("AWS CERTIFIED", ["AI Practitioner"]),
          ("AWS CERTIFIED", ["Solutions Architect"])]),
        ("Foundations", "Security and data",
         [("SECURITY", ["Cybersecurity Foundation"]),
          ("DATA", ["Data Analytics Essentials"]),
          ("NEXT", ["Kubernetes"])]),
    ]
    W, PH, GAP = 850, 116, 12
    H = 3 * PH + 2 * GAP
    X0, X1 = 244, 824            # line start / end
    NX = [310, 508, 706]         # node x positions
    DUR = 7.0
    defs = ('<linearGradient id="tl" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
            '<stop offset="1" stop-color="#fff" stop-opacity=".95"/></linearGradient>')
    body = f'<rect width="{W}" height="{H}" fill="{BG}"/>'
    for li, (name, sub, items) in enumerate(lanes):
        y0 = li * (PH + GAP)
        ly = y0 + 40
        b = li * 1.1
        defs += f'<clipPath id="lc{li}"><rect x="{X0-12}" y="{y0}" width="{X1-X0+24}" height="{PH}"/></clipPath>'
        g = (f'<rect x=".5" y="{y0+.5}" width="{W-1}" height="{PH-1}" rx="16" fill="{PANEL}" stroke="{LINE}"/>'
             f'<text x="30" y="{y0+50}" font-family="{SERIF}" font-size="24" font-weight="600" fill="{TXT}">{esc(name)}</text>'
             f'<text x="30" y="{y0+72}" font-family="{MONO}" font-size="10.5" fill="{DIM}">{esc(sub)}</text>'
             f'<line x1="206" y1="{y0+22}" x2="206" y2="{y0+PH-22}" stroke="{LINE}"/>'
             # rail
             f'<line x1="{X0}" y1="{ly}" x2="{X1}" y2="{ly}" stroke="{LINE}" stroke-width="2"/>'
             f'<circle cx="{X1+8}" cy="{ly}" r="3" fill="{LINE}"/>'
             # travelling packet + trail
             f'<g clip-path="url(#lc{li})">'
             f'<rect x="{X0-90}" y="{ly-1}" width="90" height="2" fill="url(#tl)" opacity="0">'
             f'<animate attributeName="x" values="{X0-90};{X1-90};{X1-90}" keyTimes="0;.75;1" dur="{DUR}s" begin="{b}s" repeatCount="indefinite"/>'
             f'<animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;.04;.72;.78;1" dur="{DUR}s" begin="{b}s" repeatCount="indefinite"/></rect></g>'
             f'<circle cx="{X0}" cy="{ly}" r="3.2" fill="#fff" opacity="0">'
             f'<animate attributeName="cx" values="{X0};{X1};{X1}" keyTimes="0;.75;1" dur="{DUR}s" begin="{b}s" repeatCount="indefinite"/>'
             f'<animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;.04;.72;.78;1" dur="{DUR}s" begin="{b}s" repeatCount="indefinite"/></circle>')
        for ni, (pre, lines) in enumerate(items):
            nx = NX[ni]
            t = (nx - X0) / (X1 - X0) * .75
            nxt = pre == "NEXT"
            if nxt:
                g += (f'<circle cx="{nx}" cy="{ly}" r="13" fill="{BG}" stroke="{C2}" stroke-width="1.4" stroke-dasharray="3 3"/>'
                      f'<circle cx="{nx}" cy="{ly}" r="3.5" fill="{ACCENT}"><animate attributeName="opacity" values="1;.25;1" dur="1.8s" repeatCount="indefinite"/></circle>')
            else:
                g += (f'<circle cx="{nx}" cy="{ly}" r="13" fill="{BG}" stroke="{ACCENT}" stroke-opacity=".8" stroke-width="1.4"/>'
                      f'<circle cx="{nx}" cy="{ly}" r="13" fill="{ACCENT}" fill-opacity=".12"/>'
                      f'<path d="M{nx-5},{ly} l3.4,3.6 l6.6,-7.2" fill="none" stroke="{ACCENT}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/>')
            g += (f'<circle cx="{nx}" cy="{ly}" r="13" fill="none" stroke="#fff" stroke-width="1.5" opacity="0">'
                  f'<animate attributeName="r" values="13;13;13;28;28" keyTimes="0;{t:.3f};{t+.02:.3f};{t+.17:.3f};1" dur="{DUR}s" begin="{b}s" repeatCount="indefinite"/>'
                  f'<animate attributeName="opacity" values="0;0;.65;0;0" keyTimes="0;{t:.3f};{t+.02:.3f};{t+.17:.3f};1" dur="{DUR}s" begin="{b}s" repeatCount="indefinite"/></circle>')
            g += f'<text x="{nx}" y="{y0+72}" text-anchor="middle" font-family="{MONO}" font-size="9.5" letter-spacing="2.4" fill="{DIM}">{pre}</text>'
            for k, ln in enumerate(lines):
                g += (f'<text x="{nx}" y="{y0+90+k*15}" text-anchor="middle" font-family="{SANS}" font-size="12.5" font-weight="600" '
                      f'fill="{C2 if nxt else TXT}">{esc(ln)}</text>')
        body += g
    save("credentials.svg", svg(W, H, defs, body))


# ------------------------------------------------------------------ CONTACT CARD
def contact():
    W, H = 850, 150
    cx, cy = 736, 75
    rings = "".join(
        f'<circle cx="{cx}" cy="{cy}" r="8" fill="none" stroke="{ACCENT}" stroke-width="1.4" opacity="0">'
        f'<animate attributeName="r" values="8;62" dur="4.2s" begin="{i*1.4}s" repeatCount="indefinite"/>'
        f'<animate attributeName="opacity" values="0;.5;0" keyTimes="0;.15;1" dur="4.2s" begin="{i*1.4}s" repeatCount="indefinite"/></circle>'
        for i in range(3))
    defs = ('<linearGradient id="sw" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
            '<stop offset=".5" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
            '<clipPath id="cc"><rect x="0" y="0" width="850" height="150" rx="18"/></clipPath>'
            '<radialGradient id="gl" cx="736" cy="75" r="150" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff" stop-opacity=".07"/>'
            '<stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>')
    body = (f'<rect width="{W}" height="{H}" fill="{BG}"/>'
            f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="18" fill="{PANEL}" stroke="{LINE}"/>'
            f'<g clip-path="url(#cc)"><rect width="{W}" height="{H}" fill="url(#gl)"/>'
            f'<rect x="-200" y="{H-2}" width="200" height="2" fill="url(#sw)"><animate attributeName="x" values="-200;850;850" keyTimes="0;.5;1" dur="6s" repeatCount="indefinite"/></rect></g>'
            f'{rings}'
            f'<circle cx="{cx}" cy="{cy}" r="5" fill="{ACCENT}"/>'
            f'<text x="36" y="70" font-family="{SERIF}" font-size="34" font-weight="600" fill="{TXT}">Open to collaborations</text>'
            f'<text x="36" y="104" font-family="{SANS}" font-size="15" fill="{DIM}">Open-source work and interesting problems are always welcome.</text>')
    save("contact.svg", svg(W, H, defs, body))


# ------------------------------------------------------------------ BUTTONS
def button(name, text):
    W, H = 232, 56
    defs = (lg("g", C1, C2, 0, 1, 0, 0) + f'<clipPath id="p"><rect width="{W}" height="{H}" rx="28"/></clipPath>'
            '<linearGradient id="sh" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".22"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>')
    body = (f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="27" fill="{PANEL}" stroke="url(#g)" stroke-width="1.6"/>'
            f'<g clip-path="url(#p)"><rect x="-70" y="0" width="60" height="{H}" fill="url(#sh)" transform="skewX(-20)"><animate attributeName="x" values="-90;{W+40};{W+40}" keyTimes="0;.4;1" dur="3.6s" repeatCount="indefinite"/></rect></g>'
            f'<text x="30" y="34" font-family="{MONO}" font-size="13" font-weight="700" letter-spacing="4" fill="{TXT}">{text}</text>'
            f'<path d="M-7,0 H7 M2.5,-5 L7.5,0 L2.5,5" fill="none" stroke="{C1}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" transform="translate({W-38} 28)">'
            f'<animateTransform attributeName="transform" type="translate" values="{W-40} 28;{W-32} 28;{W-40} 28" dur="1.5s" repeatCount="indefinite"/></path>')
    save(name, svg(W, H, defs, body))


# ------------------------------------------------------------------ FOOTER
def footer():
    W, H = 850, 210
    def wave(y, amp, wl, dur, op, rev=False):
        d = f"M0,{y} q{wl/4},{-amp} {wl/2},0" + f" t{wl/2},0" * int(2.3 * W / (wl / 2))
        end = int(2.3 * W / (wl / 2)) * (wl / 2) + wl / 2
        d += f" L{end},{H} L0,{H} Z"
        a, b = (-W, 0) if rev else (0, -W)
        return (f'<path d="{d}" fill="url(#wg)" opacity="{op}"><animateTransform attributeName="transform" type="translate" from="{a} 0" to="{b} 0" dur="{dur}s" repeatCount="indefinite"/></path>')
    defs = (lg("wg", C1, C2, 0, 1, 0, 0) + lg("tg", TXT, C1, 0, 1, 0, 0) +
            f'<linearGradient id="fd" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{BG}"/><stop offset=".5" stop-color="{BG}" stop-opacity="0"/></linearGradient>'
            f'<linearGradient id="ln" x1="0" x2="1"><stop offset="0" stop-color="{C1}" stop-opacity="0"/><stop offset=".5" stop-color="{C1}" stop-opacity=".7"/><stop offset="1" stop-color="{C2}" stop-opacity="0"/></linearGradient>')
    body = (f'<rect width="{W}" height="{H}" fill="{BG}"/>'
            + wave(136, 14, 425, 16, .10) + wave(150, 12, 283, 11, .14, True) + wave(166, 10, 425, 8, .22)
            + f'<rect width="{W}" height="{H}" fill="url(#fd)"/>'
            f'<rect y="0" width="{W}" height="1.5" fill="url(#ln)"/>'
            f'<text x="425" y="74" text-anchor="middle" font-family="{SERIF}" font-size="20" font-weight="400" letter-spacing="10" fill="{TXT}">SHIVANAND SHUKLA</text>'
            f'<text x="425" y="102" text-anchor="middle" font-family="{MONO}" font-size="11" letter-spacing="4" fill="{DIM}">FULL STACK · DEVOPS · COMPUTER VISION · 2026</text>')
    save("footer.svg", svg(W, H, defs, body))


hero(); ticker(); about(); stack(); credentials(); contact(); footer()
for n, i, t in [("t1.svg", "01", "ABOUT"), ("t2.svg", "02", "STACK"), ("t3.svg", "03", "WORK"),
                ("t4.svg", "04", "ACTIVITY"), ("t5.svg", "05", "CREDENTIALS"), ("t6.svg", "06", "CONTACT")]:
    title(n, i, t)
project("p1.svg", "01", "IN PROGRESS", "Dental X-ray Detection", ["AI detection of dental disease from X-rays", "using YOLOv11 + SAM, served through Flask."], ["REACT", "NODE", "MONGODB", "YOLOv11", "FLASK"], "progress", 0)
project("p2.svg", "02", "SHIPPED", "ISP Automation System", ["Complete ISP management and billing:", "customers, plans and daily operations."], ["REACT", "NODE", "EXPRESS", "MONGODB"], "shipped", 1)
project("p3.svg", "03", "SHIPPED", "Event Management", ["Event booking and management platform", "with registrations and an admin panel."], ["DJANGO", "PYTHON", "SQLITE", "BOOTSTRAP"], "shipped", 2)
project("p4.svg", "04", "LIVE", "Portfolio Website", ["Responsive personal portfolio with", "projects, resume and contact details."], ["REACT", "JS", "CSS", "GH PAGES"], "live", 3)
button("b-linkedin.svg", "LINKEDIN"); button("b-email.svg", "EMAIL"); button("b-portfolio.svg", "PORTFOLIO")
print(sorted(os.listdir(OUT)))

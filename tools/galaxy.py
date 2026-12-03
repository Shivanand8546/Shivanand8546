"""Skill Galaxy: improved version. Run: python tools/galaxy.py  -> assets/galaxy.svg"""
import math, os, random
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets"); os.makedirs(OUT, exist_ok=True)
W, H, CX, CY, SQ = 1200, 560, 600, 290, 0.4
MONO = "'SF Mono','JetBrains Mono','Fira Code',Consolas,'Courier New',monospace"
SPL = ".45 0 .55 1"
rnd = random.Random(11)

planets = [  # name, color, orbit rx, period, phase, techs
    ("BACKEND", "#ff4d3d", 160, 34, -23.8, "Node · Express · Django · Flask"),
    ("DEVOPS", "#58a6ff", 235, 46, -24.2, "Docker · Jenkins · Git · Linux"),
    ("CLOUD", "#f0b429", 315, 60, -46.3, "AWS · Kubernetes"),
    ("AI", "#3fb950", 395, 76, -28.1, "YOLOv11 · SAM · Python"),
    ("ML", "#c084fc", 470, 94, -61.4, "Deep Learning · Computer Vision"),
]

def ell_perim(a, b): return math.pi * (3 * (a + b) - math.sqrt((3 * a + b) * (a + 3 * b)))

# ---------- defs
defs = ['<radialGradient id="core"><stop offset="0" stop-color="#fff"/><stop offset=".18" stop-color="#ffe3d6" stop-opacity=".9"/><stop offset=".45" stop-color="#ff4d3d" stop-opacity=".28"/><stop offset="1" stop-color="#ff4d3d" stop-opacity="0"/></radialGradient>',
        '<radialGradient id="halo"><stop offset="0" stop-color="#ff7a5c" stop-opacity=".22"/><stop offset=".5" stop-color="#7aa7ff" stop-opacity=".07"/><stop offset="1" stop-color="#7aa7ff" stop-opacity="0"/></radialGradient>',
        '<radialGradient id="nb"><stop offset="0" stop-color="#6ea8ff" stop-opacity=".11"/><stop offset="1" stop-color="#6ea8ff" stop-opacity="0"/></radialGradient>',
        '<radialGradient id="nr"><stop offset="0" stop-color="#ff4d3d" stop-opacity=".10"/><stop offset="1" stop-color="#ff4d3d" stop-opacity="0"/></radialGradient>',
        '<radialGradient id="vig" cx=".5" cy=".5" r=".72"><stop offset=".55" stop-color="#0d1117" stop-opacity="0"/><stop offset="1" stop-color="#0d1117"/></radialGradient>',
        '<linearGradient id="ss" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity=".7"/></linearGradient>',
        f'<linearGradient id="fl" gradientUnits="userSpaceOnUse" x1="{CX-260}" x2="{CX+260}" y1="0" y2="0"><stop offset="0" stop-color="#ffd9c8" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".85"/><stop offset="1" stop-color="#ffd9c8" stop-opacity="0"/></linearGradient>']
for i, (n, c, *_r) in enumerate(planets):
    defs.append(f'<radialGradient id="p{i}" cx=".35" cy=".35" r=".75"><stop offset="0" stop-color="#fff"/><stop offset=".35" stop-color="{c}"/><stop offset="1" stop-color="{c}" stop-opacity=".55"/></radialGradient>')

# ---------- background stars (twinkling)
stars = []
for _ in range(190):
    x, y, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.choice([.5, .6, .7, .9, 1.1])
    op = rnd.uniform(.2, .55)
    tw = f'<animate attributeName="opacity" values=".15;.9;.15" dur="{rnd.uniform(2.6,5.4):.1f}s" begin="-{rnd.uniform(0,6):.1f}s" repeatCount="indefinite"/>' if rnd.random() < .3 else ""
    stars.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#fff" fill-opacity="{op:.2f}">{tw}</circle>' if tw else
                 f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#fff" fill-opacity="{op:.2f}"/>')

# ---------- spiral-arm dust in 3 rings with different rotation speeds (differential rotation)
def arm_stars(rmin, rmax, n):
    out = []
    for i in range(n):
        r = rmin + (rmax - rmin) * (rnd.random() ** .85)
        arm = i % 2
        th = arm * math.pi + 3.1 * math.log(1 + r / 55) + rnd.gauss(0, .09 + r / 2400)
        x, y = r * math.cos(th), r * math.sin(th)
        t = min(1, r / 470)
        col = "#ffdec4" if t < .4 else ("#e4ecff" if t < .75 else "#a5cbff")
        if rnd.random() < .06: col = "#ff4d3d"
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.choice([.7,.8,1,1.3,1.6]):.1f}" fill="{col}" fill-opacity="{rnd.uniform(.45,1)*(1-.35*t):.2f}"/>')
    return "".join(out)

def nebula(rmin, rmax, n):
    out = []
    for i in range(n):
        r = rmin + (rmax - rmin) * rnd.random()
        th = (i % 2) * math.pi + 3.1 * math.log(1 + r / 55) + rnd.gauss(0, .25)
        out.append(f'<circle cx="{r*math.cos(th):.0f}" cy="{r*math.sin(th):.0f}" r="{rnd.uniform(60,110):.0f}" fill="url(#{"nr" if r<190 else "nb"})"/>')
    return "".join(out)

def rot(dur): return f'<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="{dur}s" repeatCount="indefinite"/>'
dust = (f'<g transform="translate({CX} {CY}) scale(1 {SQ})">'
        f'<g>{nebula(40,240,6)}{rot(260)}</g><g>{nebula(240,470,7)}{rot(420)}</g>'
        f'<g>{arm_stars(18,150,380)}{rot(150)}</g><g>{arm_stars(150,320,520)}{rot(260)}</g><g>{arm_stars(320,490,400)}{rot(420)}</g></g>')

# ---------- orbit rings + travelling highlight arcs
rings, arcs = [], []
for i, (n, c, rx, dur, ph, tech) in enumerate(planets):
    ry = rx * SQ
    rings.append(f'<ellipse cx="{CX}" cy="{CY}" rx="{rx}" ry="{ry:.1f}" fill="none" stroke="#fff" stroke-opacity=".09"/>')
    arcs.append(f'<ellipse cx="{CX}" cy="{CY}" rx="{rx}" ry="{ry:.1f}" fill="none" stroke="{c}" stroke-opacity=".75" stroke-width="1.6" stroke-linecap="round" pathLength="1000" stroke-dasharray="70 930">'
                f'<animate attributeName="stroke-dashoffset" from="0" to="-1000" dur="{dur*.8:.0f}s" begin="{ph*.5:.1f}s" repeatCount="indefinite"/></ellipse>')

# ---------- planets with trails + labels
pl = []
for i, (n, c, rx, dur, ph, tech) in enumerate(planets):
    ry = rx * SQ
    path = f"M{CX-rx},{CY} a{rx},{ry:.1f} 0 1,1 {2*rx},0 a{rx},{ry:.1f} 0 1,1 -{2*rx},0"
    speed = ell_perim(rx, ry) / dur
    tr = ""
    for k in range(1, 9):
        lag = k * 5.5 / speed
        tr += (f'<circle r="{max(.7, 5.2 - k*.55):.1f}" fill="{c}" fill-opacity="{.5 - k*.055:.2f}">'
               f'<animateMotion dur="{dur}s" begin="{ph + lag:.2f}s" repeatCount="indefinite" path="{path}"/></circle>')
    pl.append(tr + f'<g><circle r="17" fill="{c}" fill-opacity=".12"><animate attributeName="r" values="15;20;15" dur="{3+i*.4:.1f}s" repeatCount="indefinite"/></circle>'
              f'<circle r="7" fill="url(#p{i})"/>'
              f'<text x="14" y="4" font-size="11" letter-spacing="2.5" fill="#e6edf3" stroke="#0d1117" stroke-width="3" paint-order="stroke">{n}</text>'
              f'<text x="14" y="17" font-size="8" letter-spacing="1" fill="#8b949e" stroke="#0d1117" stroke-width="3" paint-order="stroke">{tech}</text>'
              f'<animateMotion dur="{dur}s" begin="{ph}s" repeatCount="indefinite" path="{path}"/></g>')

# ---------- shooting stars
shoot = ""
for (x0, y0, x1, y1, d, b) in [(160, 70, 490, 235, 13, -2), (820, 40, 1150, 205, 17, -9), (980, 150, 1310, 315, 21, -14)]:
    shoot += (f'<g><line x1="0" y1="0" x2="-90" y2="-45" stroke="url(#ss)" stroke-width="1.6" stroke-linecap="round" transform="rotate(180)"/><circle r="1.8" fill="#fff"/>'
              f'<animateTransform attributeName="transform" type="translate" values="{x0} {y0};{x0} {y0};{x1} {y1};{x1} {y1}" keyTimes="0;.8;.9;1" dur="{d}s" begin="{b}s" repeatCount="indefinite"/>'
              f'<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;.8;.81;.88;.9;1" dur="{d}s" begin="{b}s" repeatCount="indefinite"/></g>')

# ---------- core
core = (f'<circle cx="{CX}" cy="{CY}" r="120" fill="url(#core)"><animate attributeName="r" values="110;135;110" dur="6s" repeatCount="indefinite" calcMode="spline" keyTimes="0;.5;1" keySplines="{SPL};{SPL}"/></circle>'
        f'<rect x="{CX-260}" y="{CY-.7}" width="520" height="1.4" fill="url(#fl)" opacity=".7"><animate attributeName="opacity" values=".35;.8;.35" dur="6s" repeatCount="indefinite"/></rect>'
        f'<g transform="translate({CX} {CY}) scale(1 {SQ})"><circle r="30" fill="none" stroke="#ffd9c8" stroke-opacity=".55" stroke-width="2" stroke-dasharray="3 7">{rot(18)}</circle>'
        f'<circle r="46" fill="none" stroke="#ff7a5c" stroke-opacity=".35" stroke-dasharray="1 9"><animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="30s" repeatCount="indefinite"/></circle></g>'
        f'<circle cx="{CX}" cy="{CY}" r="9" fill="#fff"/>')

# ---------- labels / legend
leg_x = [440, 520, 590, 640, 690]
legend = '<g font-size="11" letter-spacing="3" fill="#8b949e">'
items = [(n, c) for n, c, *_ in planets]
total = sum(len(n) * 9.4 + 34 for n, _ in items)
x = CX - total / 2
for n, c in items:
    legend += f'<circle cx="{x+4:.0f}" cy="526" r="3.2" fill="{c}"/><text x="{x+14:.0f}" y="530">{n}</text>'
    x += len(n) * 9.4 + 34
legend += '</g>'
ui = (f'<g font-family="{MONO}"><rect x="40" y="38" width="7" height="7" fill="#ff4d3d"><animate attributeName="opacity" values="1;.3;1" dur="2.4s" repeatCount="indefinite"/></rect>'
      f'<text x="58" y="46" font-size="12" fill="#8b949e" letter-spacing="5">SKILL GALAXY</text>'
      f'<text x="1160" y="46" text-anchor="end" font-size="12" fill="#8b949e" letter-spacing="4">SHIVANAND SHUKLA</text>{legend}</g>')

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
       f'aria-label="Animated skill galaxy: Backend, DevOps, Cloud, AI and ML orbiting a glowing core"><defs>{"".join(defs)}</defs>'
       f'<rect width="{W}" height="{H}" fill="#0d1117"/>'
       f'<g opacity="0"><animate attributeName="opacity" values="0;1" dur="1.6s" fill="freeze"/>'
       f'{"".join(stars)}<ellipse cx="{CX}" cy="{CY}" rx="560" ry="230" fill="url(#halo)"/>{dust}'
       f'<g>{"".join(rings)}</g><g>{"".join(arcs)}</g>{core}<g font-family="{MONO}">{"".join(pl)}</g>{shoot}</g>'
       f'<rect width="{W}" height="{H}" fill="url(#vig)"/>{ui}</svg>')
open(os.path.join(OUT, "galaxy.svg"), "w", encoding="utf-8").write(svg)
print(len(svg))

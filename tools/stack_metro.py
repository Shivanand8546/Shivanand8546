"""Unique STACK section: a metro map. Three lines, every technology is a station, trains keep moving.
No corner labels / legends. Writes assets/stack-metro.svg (title included).  Run: python tools/stack_metro.py"""
import os, html
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets"); os.makedirs(OUT, exist_ok=True)
MONO = "'JetBrains Mono','Fira Code',Consolas,'DejaVu Sans Mono',monospace"
SERIF = "'Playfair Display','Cormorant Garamond',Georgia,'Times New Roman',serif"
BG, PANEL, LINE, TXT, DIM, C1, C2 = "#0d1117", "#161b22", "#30363d", "#e6edf3", "#8b949e", "#e6edf3", "#8b949e"
ACC, RED = "#4493f8", "#ff4438"
esc = html.escape
W, OY, RH = 850, 76, 290
H = OY + RH
X = lambda c: 100 + c * 130

LINES = [
    dict(y=OY + 70,  col=TXT, dur=9,  rev=False, st=["React", "Node.js", "Express", "MongoDB", "Flask", "Django"]),
    dict(y=OY + 145, col=ACC, dur=11, rev=True,  st=["DSA", "Java", "SQLite", "Python", "YOLOv11", "Computer Vision"]),
    dict(y=OY + 220, col=DIM, dur=8,  rev=False, st=["Linux", "Git", "Jenkins", "Docker", "Kubernetes", "AWS"]),
]
INTER = {(0, 4), (1, 4), (1, 3), (2, 3)}          # Flask<->YOLOv11, Python<->Docker
LINKS = [((0, 4), (1, 4)), ((1, 3), (2, 3))]

def pw(name): return len(name) * 6.6 + 26

rails = trains = pills = links = ""
for li, L in enumerate(LINES):
    y, col = L["y"], L["col"]
    x0, x1 = X(0) - 50, X(5) + 74
    if li == 2:   # Kubernetes -> AWS is still rolling out: dashed
        xk = X(4)
        rails += (f'<line x1="{x0}" y1="{y}" x2="{xk}" y2="{y}" stroke="{col}" stroke-width="5" stroke-linecap="round" opacity=".85"/>'
                  f'<line x1="{xk}" y1="{y}" x2="{X(5)}" y2="{y}" stroke="{col}" stroke-width="5" stroke-dasharray="3 9" stroke-linecap="round" opacity=".7"/>'
                  f'<line x1="{X(5)}" y1="{y}" x2="{x1}" y2="{y}" stroke="{col}" stroke-width="5" stroke-linecap="round" opacity=".35"/>')
    else:
        rails += f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{col}" stroke-width="5" stroke-linecap="round" opacity=".85"/>'
    for xe in (x0, x1):
        rails += f'<rect x="{xe-2}" y="{y-11}" width="4" height="22" rx="2" fill="{col}" opacity=".9"/>'
    a, b = (x1, x0) if L["rev"] else (x0, x1)
    for k in range(2):
        d = L["dur"]
        trains += (f'<g><animateMotion path="M{a},{y} H{b}" dur="{d}s" begin="-{d*k/2:.1f}s" repeatCount="indefinite"/>'
                   f'<rect x="-22" y="-8" width="44" height="16" rx="8" fill="{ACC if col==ACC else "#fff"}" opacity=".13"/>'
                   f'<rect x="-14" y="-4" width="28" height="8" rx="4" fill="{col if col!=DIM else "#c9d1d9"}"/></g>')
    for si, name in enumerate(L["st"]):
        x = X(si); w = pw(name); hot = name == "Kubernetes"; inter = (li, si) in INTER
        if hot:
            pills += f'<ellipse cx="{x}" cy="{y}" rx="{w/2+10}" ry="24" fill="{RED}" opacity=".18"><animate attributeName="opacity" values=".05;.3;.05" dur="2s" repeatCount="indefinite"/></ellipse>'
        if inter:
            pills += f'<rect x="{x-w/2-4}" y="{y-19}" width="{w+8}" height="38" rx="19" fill="none" stroke="{TXT}" stroke-opacity=".35"/>'
        stroke = RED if hot else col
        pills += (f'<rect x="{x-w/2}" y="{y-15}" width="{w}" height="30" rx="15" fill="{PANEL}" stroke="{stroke}" stroke-width="1.8">'
                  + (f'<animate attributeName="stroke-opacity" values=".35;1;.35" dur="2s" repeatCount="indefinite"/>' if hot else '') + '</rect>'
                  f'<text x="{x}" y="{y+4}" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="{700 if inter else 500}" fill="{TXT}">{esc(name)}</text>')
for n, ((la, sa), (lb, sb)) in enumerate(LINKS):
    x = X(sa); ya, yb = LINES[la]["y"] + 19, LINES[lb]["y"] - 19
    links += (f'<line x1="{x}" y1="{ya}" x2="{x}" y2="{yb}" stroke="{TXT}" stroke-opacity=".55" stroke-width="3" stroke-linecap="round"/>'
              f'<circle cx="{x}" r="3" fill="{ACC}"><animate attributeName="cy" values="{ya};{yb}" dur="1.6s" begin="{n*.5}s" repeatCount="indefinite"/></circle>')

title = (f'<rect x="0" y="12" width="40" height="40" rx="11" fill="url(#g)"/>'
         f'<text x="20" y="38" text-anchor="middle" font-family="{MONO}" font-size="15" font-weight="700" fill="{BG}">02</text>'
         f'<text x="56" y="40" font-family="{SERIF}" font-size="22" font-weight="600" letter-spacing="3" fill="{TXT}" textLength="90" lengthAdjust="spacing">STACK</text>'
         f'<line x1="164" y1="32" x2="{W-20}" y2="32" stroke="{LINE}" stroke-width="2"/>'
         f'<rect x="164" y="31" width="90" height="2" fill="url(#tr)"><animate attributeName="x" values="74;{W-20}" dur="3.4s" repeatCount="indefinite"/></rect>'
         f'<circle cx="{W-12}" cy="32" r="4" fill="{ACC}"><animate attributeName="opacity" values="1;.2;1" dur="1.6s" repeatCount="indefinite"/></circle>')
defs = (f'<linearGradient id="g" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="{C1}"/><stop offset="1" stop-color="{C2}"/></linearGradient>'
        f'<linearGradient id="tr"><stop offset="0" stop-color="{C1}" stop-opacity="0"/><stop offset=".5" stop-color="{C1}"/><stop offset="1" stop-color="{C2}" stop-opacity="0"/></linearGradient>')
alt = ("Stack as a metro map. Web line: React, Node.js, Express, MongoDB, Flask, Django. AI and foundations line: DSA, Java, SQLite, Python, YOLOv11, Computer Vision. "
       "DevOps line: Linux, Git, Jenkins, Docker, Kubernetes (learning), AWS.")
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(alt)}">'
       f'<defs>{defs}</defs><rect width="{W}" height="{H}" fill="{BG}"/>{title}{rails}{links}{trains}{pills}</svg>')
open(os.path.join(OUT, "stack-metro.svg"), "w", encoding="utf-8").write(svg)
print("ok", len(svg), H)

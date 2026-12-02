"""Builds assets/activity.svg (section 04) from your real GitHub contribution data.
No third-party image services: GitHub API -> one self-contained animated SVG.

  GITHUB_TOKEN=... python tools/update_activity.py          # real data
  python tools/update_activity.py --demo                    # fake data, design preview only
"""
import os, sys, json, random, html, urllib.request
from datetime import date, timedelta

USER = os.environ.get("GH_USER", "Shivanand8546")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "activity.svg")

SANS = "'Segoe UI','Helvetica Neue',Arial,sans-serif"
MONO = "'JetBrains Mono','Fira Code',Consolas,'DejaVu Sans Mono',monospace"
PANEL, PANEL2, LINE = "#161b22", "#1c2128", "#30363d"
TXT, DIM, C1, C2 = "#e6edf3", "#8b949e", "#e6edf3", "#8b949e"
ACCENT = "#ff4438"                       # same red as the streak/graph widgets
LEVELS = ["#21262d", "#3d444d", "#6e7681", "#adb5bd", "#e6edf3"]
esc = html.escape

QUERY = """query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{
totalContributions weeks{contributionDays{date contributionCount contributionLevel}}}}}}"""
LV = {"NONE": 0, "FIRST_QUARTILE": 1, "SECOND_QUARTILE": 2, "THIRD_QUARTILE": 3, "FOURTH_QUARTILE": 4}


def fetch():
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"u": USER}}).encode(),
        headers={"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "Content-Type": "application/json"})
    cal = json.load(urllib.request.urlopen(req, timeout=30))["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    weeks = [[(date.fromisoformat(d["date"]), d["contributionCount"], LV[d["contributionLevel"]])
              for d in w["contributionDays"]] for w in cal["weeks"]]
    return weeks, cal["totalContributions"]


def demo():
    rnd, end = random.Random(7), date(2026, 12, 3)
    start = end - timedelta(days=364)
    start -= timedelta(days=(start.weekday() + 1) % 7)          # back to Sunday
    days, d = [], start
    while d <= end:
        hot = 1.0 if d.month in (3, 4, 9, 10, 11) else .45
        n = 0 if rnd.random() > .62 * hot + .12 else rnd.choice([1, 1, 2, 3, 4, 6, 9, 13])
        days.append((d, n)); d += timedelta(days=1)
    mx = max(n for _, n in days)
    lvl = lambda n: 0 if n == 0 else min(4, 1 + int(n * 4 / (mx + 1)))
    days = [(d, n, lvl(n)) for d, n in days]
    weeks = [days[i:i + 7] for i in range(0, len(days), 7)]
    return weeks, sum(n for _, n, _ in days)


def stats(weeks):
    days = [d for w in weeks for d in w]
    best_run = run = 0
    for _, n, _ in days:
        run = run + 1 if n else 0
        best_run = max(best_run, run)
    i = len(days) - 1
    if days[i][1] == 0: i -= 1                                   # today not done yet: streak still alive
    cur = 0
    while i >= 0 and days[i][1]: cur += 1; i -= 1
    best = max(days, key=lambda x: x[1])
    return dict(cur=cur, longest=best_run, best_n=best[1], best_d=best[0], active=sum(1 for d in days if d[1]), last=days[-1][0])


def render(data):
    W, H = 850, 318
    weeks, total = data if data else ([], 0)
    st = stats(weeks) if data else None
    px, gx, gy, cs, pitch = 28, 62, 160, 11, 14.4

    def tile(i, label, num, unit, sub):
        x, y, w = px + i * 201.5, 28, 189.5
        return (f'<rect x="{x}" y="{y}" width="{w}" height="94" rx="12" fill="#fff" fill-opacity=".03" stroke="{LINE}"/>'
                f'<rect x="{x}" y="{y+16}" width="3" height="14" rx="1.5" fill="url(#g)"/>'
                f'<text x="{x+16}" y="{y+27}" font-family="{MONO}" font-size="10" letter-spacing="2.2" fill="{DIM}">{label}</text>'
                f'<text x="{x+16}" y="{y+64}" font-family="{SANS}" font-size="34" font-weight="800" fill="{TXT}">{num}'
                f'<tspan font-size="13" font-weight="500" fill="{DIM}" dx="6">{unit}</tspan></text>'
                f'<text x="{x+16}" y="{y+83}" font-family="{SANS}" font-size="12" fill="{DIM}">{sub}</text>')

    if st:
        fm = lambda d: d.strftime("%b %d").replace(" 0", " ")
        tiles = (tile(0, "CONTRIBUTIONS", f"{total:,}", "", "in the last 12 months")
                 + tile(1, "CURRENT STREAK", st["cur"], "days" if st["cur"] != 1 else "day", f'{st["active"]} active days this year')
                 + tile(2, "LONGEST STREAK", st["longest"], "days" if st["longest"] != 1 else "day", "best run, last 12 months")
                 + tile(3, "BEST DAY", st["best_n"], "commits", fm(st["best_d"])))
    else:
        tiles = "".join(tile(i, l, "—", "", "syncing with GitHub…") for i, l in enumerate(["CONTRIBUTIONS", "CURRENT STREAK", "LONGEST STREAK", "BEST DAY"]))

    cells, clip, months, last_m = "", "", "", None
    ncols = len(weeks) if weeks else 53
    for c in range(ncols):
        for r in range(7):
            x, y = gx + c * pitch, gy + r * pitch
            lvl, today = 0, False
            if weeks and r < len(weeks[c]):
                d, n, lvl = weeks[c][r]
                today = d == st["last"]
            elif weeks:
                continue
            cells += f'<rect x="{x:.1f}" y="{y:.1f}" width="{cs}" height="{cs}" rx="2.6" fill="{LEVELS[lvl]}"/>'
            clip += f'<rect x="{x:.1f}" y="{y:.1f}" width="{cs}" height="{cs}" rx="2.6"/>'
            if today:
                cells += (f'<rect x="{x-1.5:.1f}" y="{y-1.5:.1f}" width="{cs+3}" height="{cs+3}" rx="4" fill="none" stroke="{ACCENT}" stroke-width="1.5">'
                          f'<animate attributeName="stroke-opacity" values="1;.15;1" dur="1.6s" repeatCount="indefinite"/></rect>'
                          f'<rect x="{x:.1f}" y="{y:.1f}" width="{cs}" height="{cs}" rx="2.6" fill="{ACCENT}" fill-opacity=".9"/>')
        if weeks and weeks[c]:
            d0 = weeks[c][0][0]
            if d0.day <= 7 and d0.month != last_m and c <= ncols - 3:
                months += f'<text x="{gx + c*pitch:.1f}" y="{gy-12}" font-family="{MONO}" font-size="10" letter-spacing="1.5" fill="{DIM}">{d0.strftime("%b").upper()}</text>'
                last_m = d0.month
    gw = ncols * pitch
    daylab = "".join(f'<text x="{gx-10}" y="{gy + r*pitch + 9.5}" text-anchor="end" font-family="{MONO}" font-size="9.5" letter-spacing="1" fill="{DIM}">{t}</text>'
                     for r, t in [(1, "MON"), (3, "WED"), (5, "FRI")])

    lx = px + 34
    legend = (f'<text x="{lx}" y="{gy+7*pitch+27}" font-family="{MONO}" font-size="9.5" letter-spacing="1.5" fill="{DIM}">LESS</text>'
              + "".join(f'<rect x="{lx+36+i*16}" y="{gy+7*pitch+18}" width="11" height="11" rx="2.6" fill="{LEVELS[i]}"/>' for i in range(5))
              + f'<text x="{lx+36+5*16+6}" y="{gy+7*pitch+27}" font-family="{MONO}" font-size="9.5" letter-spacing="1.5" fill="{DIM}">MORE</text>')
    upd = (st["last"].isoformat() if st else "pending first run")
    mtxt = f"@{USER.upper()} · UPDATED {upd}"
    meta = (f'<circle cx="{W-px-len(mtxt)*7.55-12:.1f}" cy="{gy+7*pitch+23.5}" r="3" fill="{ACCENT}"><animate attributeName="opacity" values="1;.2;1" dur="1.6s" repeatCount="indefinite"/></circle>'
            f'<text x="{W-px}" y="{gy+7*pitch+27}" text-anchor="end" font-family="{MONO}" font-size="9.5" letter-spacing="1.5" fill="{DIM}">{esc(mtxt)}</text>')

    defs = (f'<linearGradient id="g" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{C1}"/><stop offset="1" stop-color="{C2}"/></linearGradient>'
            f'<linearGradient id="pg" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{PANEL2}"/><stop offset="1" stop-color="{PANEL}"/></linearGradient>'
            f'<radialGradient id="gl" cx=".92" cy=".04" r=".7"><stop offset="0" stop-color="{C1}" stop-opacity=".16"/><stop offset="1" stop-color="{C1}" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="bd" x1="0" x2="1"><stop offset="0" stop-color="{C1}" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="{C1}" stop-opacity="0"/></linearGradient>'
            f'<clipPath id="cl">{clip}</clipPath>')
    sweep = (f'<g clip-path="url(#cl)"><rect x="{gx-120}" y="{gy-4}" width="120" height="{7*pitch+8}" fill="url(#bd)" opacity=".5">'
             f'<animate attributeName="x" values="{gx-120};{gx+gw}" dur="5.5s" repeatCount="indefinite"/></rect></g>')
    body = (f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="url(#pg)" stroke="{LINE}"/>'
            f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="url(#gl)"/>'
            f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="15.5" fill="none" stroke="url(#g)" stroke-width="1.6" pathLength="1000" stroke-dasharray="90 910">'
            f'<animate attributeName="stroke-dashoffset" from="0" to="-1000" dur="7s" repeatCount="indefinite"/></rect>'
            f'{tiles}{months}{daylab}{cells}{sweep}{legend}{meta}')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
            f'aria-label="GitHub activity for {USER}: contribution heatmap, streaks and totals for the last 12 months">'
            f'<defs>{defs}</defs>{body}</svg>')


if __name__ == "__main__":
    if "--empty" in sys.argv: data = None
    elif "--demo" in sys.argv: data = demo()
    else: data = fetch()
    out = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else OUT
    open(out, "w", encoding="utf-8").write(render(data))
    print("wrote", os.path.abspath(out))

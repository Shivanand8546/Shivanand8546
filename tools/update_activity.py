"""Builds assets/activity.svg + assets/activity-graph.svg (section 04, fully static) from your real GitHub contribution data.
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
BG, LINE = "#0d1117", "#30363d"
TXT, DIM, C1, C2 = "#e6edf3", "#8b949e", "#e6edf3", "#8b949e"
ACCENT = "#ff4438"                       # same red as the streak/graph widgets
LEVELS = ["#161b22", "#3d444d", "#6e7681", "#adb5bd", "#e6edf3"]
esc = html.escape

QUERY = """query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{
totalContributions weeks{contributionDays{date contributionCount contributionLevel}}}}}}"""
LV = {"NONE": 0, "FIRST_QUARTILE": 1, "SECOND_QUARTILE": 2, "THIRD_QUARTILE": 3, "FOURTH_QUARTILE": 4}


def fetch():
    if not os.environ.get("GITHUB_TOKEN"):
        sys.exit("GITHUB_TOKEN missing - run this through the GitHub Action, or use --demo for a preview")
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
    W = 850
    weeks, total = data if data else ([], 0)
    st = stats(weeks) if data else None
    px, gx, gy, cs, pitch = 0, 40, 132, 12, (850 - 40 - 10) / 53
    H = int(gy + 7 * pitch + 34)

    def tile(i, label, num, unit, sub):
        x, y = i * 212.5, 4
        return (f'<rect x="{x}" y="{y+2}" width="3" height="14" rx="1.5" fill="{C2}"/>'
                f'<text x="{x+16}" y="{y+13}" font-family="{MONO}" font-size="10" letter-spacing="2.2" fill="{DIM}">{label}</text>'
                f'<text x="{x+16}" y="{y+52}" font-family="{SANS}" font-size="34" font-weight="800" fill="{TXT}">{num}'
                f'<tspan font-size="13" font-weight="500" fill="{DIM}" dx="6">{unit}</tspan></text>'
                f'<text x="{x+16}" y="{y+72}" font-family="{SANS}" font-size="12" fill="{DIM}">{sub}</text>')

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
            cells += f'<rect x="{x:.1f}" y="{y:.1f}" width="{cs}" height="{cs}" rx="3" fill="{LEVELS[lvl]}"/>'
            if today:
                cells += f'<rect x="{x:.1f}" y="{y:.1f}" width="{cs}" height="{cs}" rx="3" fill="{ACCENT}"/>'
        if weeks and weeks[c]:
            d0 = weeks[c][0][0]
            if d0.day <= 7 and d0.month != last_m and c <= ncols - 3:
                months += f'<text x="{gx + c*pitch:.1f}" y="{gy-12}" font-family="{MONO}" font-size="10" letter-spacing="1.5" fill="{DIM}">{d0.strftime("%b").upper()}</text>'
                last_m = d0.month
    gw = ncols * pitch
    daylab = "".join(f'<text x="{gx-10}" y="{gy + r*pitch + 9.5}" text-anchor="end" font-family="{MONO}" font-size="9.5" letter-spacing="1" fill="{DIM}">{t}</text>'
                     for r, t in [(1, "MON"), (3, "WED"), (5, "FRI")])

    lx = 40
    legend = (f'<text x="{lx}" y="{gy+7*pitch+27}" font-family="{MONO}" font-size="9.5" letter-spacing="1.5" fill="{DIM}">LESS</text>'
              + "".join(f'<rect x="{lx+36+i*16}" y="{gy+7*pitch+18}" width="12" height="12" rx="3" fill="{LEVELS[i]}"/>' for i in range(5))
              + f'<text x="{lx+36+5*16+6}" y="{gy+7*pitch+27}" font-family="{MONO}" font-size="9.5" letter-spacing="1.5" fill="{DIM}">MORE</text>')
    upd = (st["last"].isoformat() if st else "pending first run")
    mtxt = f"@{USER.upper()} · UPDATED {upd}"
    meta = (f'<circle cx="{W-8-len(mtxt)*7.55-12:.1f}" cy="{gy+7*pitch+23.5}" r="3" fill="{ACCENT}"/>'
            f'<text x="{W-8}" y="{gy+7*pitch+27}" text-anchor="end" font-family="{MONO}" font-size="9.5" letter-spacing="1.5" fill="{DIM}">{esc(mtxt)}</text>')

    defs = f'<linearGradient id="g" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{C1}"/><stop offset="1" stop-color="{C2}"/></linearGradient>'
    body = (f'<rect width="{W}" height="{H}" fill="{BG}"/>'
            f'{tiles}{months}{daylab}{cells}{legend}{meta}')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
            f'aria-label="GitHub activity for {USER}: contribution heatmap, streaks and totals for the last 12 months">'
            f'<defs>{defs}</defs>{body}</svg>')


def graph(data):
    """Static line graph of the last 31 days - same look as the old activity-graph widget."""
    W, H = 850, 260
    L, R, T, B = 40, 16, 58, 40
    days = [d for w in data[0] for d in w][-31:] if data else []
    GREY = "#8a8a8a"
    top = max([n for _, n, _ in days] + [4]) if days else 4
    step = 1 if top <= 5 else (2 if top <= 12 else (5 if top <= 30 else 10))
    top = -(-top // step) * step
    pw, ph = W - L - R, H - T - B
    X = lambda i: L + (pw * i / (len(days) - 1) if len(days) > 1 else 0)
    Y = lambda v: T + ph - ph * v / top
    grid = ""
    for v in range(0, top + 1, step):
        grid += (f'<line x1="{L}" y1="{Y(v):.1f}" x2="{W-R}" y2="{Y(v):.1f}" stroke="{LINE}" stroke-dasharray="2 5"/>'
                 f'<text x="{L-12}" y="{Y(v)+4:.1f}" text-anchor="end" font-family="{MONO}" font-size="10" fill="{GREY}">{v}</text>')
    pts = [(X(i), Y(n)) for i, (_, n, _) in enumerate(days)]
    line = area = dots = xl = ""
    if pts:
        poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        area = f'<polygon points="{L},{Y(0):.1f} {poly} {pts[-1][0]:.1f},{Y(0):.1f}" fill="#fff" fill-opacity=".08"/>'
        line = f'<polyline points="{poly}" fill="none" stroke="#fff" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>'
        dots = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="{ACCENT}"/>' for x, y in pts)
        for i in range(0, len(days), 5):
            xl += f'<text x="{X(i):.1f}" y="{H-16}" text-anchor="{"end" if i == len(days) - 1 else "middle"}" font-family="{MONO}" font-size="10" fill="{GREY}">{days[i][0].strftime("%b %d").replace(" 0", " ")}</text>'
    else:
        grid += f'<text x="{W/2}" y="{T+ph/2}" text-anchor="middle" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{GREY}">SYNCING WITH GITHUB…</text>'
    title = (f'<text x="0" y="30" font-family="{MONO}" font-size="11" letter-spacing="3" fill="{TXT}">CONTRIBUTION ACTIVITY</text>'
             f'<text x="{W-R}" y="30" text-anchor="end" font-family="{MONO}" font-size="10" letter-spacing="2" fill="{GREY}">LAST 31 DAYS</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
            f'aria-label="Contribution activity graph for the last 31 days">'
            f'<rect width="{W}" height="{H}" fill="{BG}"/>{title}{grid}{area}{line}{dots}{xl}</svg>')


if __name__ == "__main__":
    if "--empty" in sys.argv: data = None
    elif "--demo" in sys.argv: data = demo()
    else: data = fetch()
    d = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else os.path.dirname(OUT)
    for name, fn in [("activity.svg", render), ("activity-graph.svg", graph)]:
        path = os.path.join(d, name)
        open(path, "w", encoding="utf-8").write(fn(data))
        print("wrote", os.path.abspath(path))

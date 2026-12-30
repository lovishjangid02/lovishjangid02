"""Edit the DETAILS below. The GitHub Action re-runs this file daily with your live stats."""
import os, random, json, datetime, urllib.request
from xml.sax.saxutils import escape

# ---------------- DETAILS ----------------
NAME     = "LOVISH"             # big pixel text: A-Z, 0-9, space
USERNAME = "lovishjangid02"
ROLE     = "Computer Science Student | Full-Stack Developer"
LOCATION = "Jaipur, Rajasthan, India"
TAGLINE  = "Building web apps, one commit at a time."
ABOUT = [
    ("goal",    "Seeking software development internships"),
    ("intern",  "Python Programming Intern, GRRAS Solutions (2026)"),
    ("built",   "SanchayX, EduPortal, SkyWatch and more"),
    ("hack",    "Top 8 at PIET hackathon, plus several more"),
    ("college", "B.Tech CSE, Arya College of Engineering '29"),
]
PROJECTS = [  # (name, one line: max 54 chars, tech, repo link)
    ("SanchayX (team)", "Discover financial help and government schemes", "React, Python, FastAPI, MongoDB", ""),
    ("Conference Websites", "Animated sites for ICAIETSS-2027 and ICETIS 2026", "JavaScript, GSAP, WebGL2", ""),
    ("EduPortal", "Student records, attendance, grades and results", "Python, Flask, JavaScript, JSON", ""),
    ("SkyWatch", "City search, 7-day forecast and interactive map", "Weather and map app", ""),
    ("City Route Finder", "Console app that explores connections and finds paths", "C++, Graphs, BFS, DFS", ""),
    ("Campus Sarthi", "Modular campus app for students and admins", "C++, OOP", ""),
]
ROLES = ["Full-Stack Developer", "Python Programmer", "Problem Solver"]  # rotate in the header
AVATAR = False        # True shows a pixel avatar beside your name
PHOTO = "photo.jpg"   # optional: put your photo next to this file for a pixel portrait
LINKS = {"GitHub": "https://github.com/lovishjangid02",
         "LinkedIn": "https://linkedin.com/in/lovish-jangid",
         "Portfolio": "https://hey-lovish.vercel.app", "Email": ""}  # email: "mailto:you@example.com"
STACK = {
    "languages": ["C", "C++", "Python", "Java", "JavaScript", "SQL"],
    "frontend":  ["HTML", "CSS", "React"],
    "backend":   ["FastAPI", "Flask", "MongoDB", "MongoDB Compass"],
    "concepts":  ["OOP", "DSA", "Graphs (BFS, DFS)", "Problem Solving"],
    "tools":     ["Git", "GitHub", "Postman", "Vercel"],
}
# -----------------------------------------

if USERNAME == "your-username":
    USERNAME = os.environ.get("GITHUB_REPOSITORY_OWNER", USERNAME)
THEMES = {
    "dark":  dict(BG="#0b1418", PANEL="#10242a", LINE="#1d3a40", ACC="#2ee6c5", ACC2="#38bdf8", TXT="#e6f4f1", DIM="#6b8a90"),
    "light": dict(BG="#f7fbfa", PANEL="#e8f3f1", LINE="#c6deda", ACC="#0b8f7a", ACC2="#0369a1", TXT="#10242a", DIM="#55737a"),
}
globals().update(THEMES["dark"])
W = 900
FONT = {
 'A':"01110 10001 10001 11111 10001 10001 10001",'B':"11110 10001 10001 11110 10001 10001 11110",
 'C':"01111 10000 10000 10000 10000 10000 01111",'D':"11110 10001 10001 10001 10001 10001 11110",
 'E':"11111 10000 10000 11110 10000 10000 11111",'F':"11111 10000 10000 11110 10000 10000 10000",
 'G':"01111 10000 10000 10111 10001 10001 01111",'H':"10001 10001 10001 11111 10001 10001 10001",
 'I':"11111 00100 00100 00100 00100 00100 11111",'J':"00111 00010 00010 00010 00010 10010 01100",
 'K':"10001 10010 10100 11000 10100 10010 10001",'L':"10000 10000 10000 10000 10000 10000 11111",
 'M':"10001 11011 10101 10101 10001 10001 10001",'N':"10001 11001 10101 10011 10001 10001 10001",
 'O':"01110 10001 10001 10001 10001 10001 01110",'P':"11110 10001 10001 11110 10000 10000 10000",
 'Q':"01110 10001 10001 10001 10101 10010 01101",'R':"11110 10001 10001 11110 10100 10010 10001",
 'S':"01111 10000 10000 01110 00001 00001 11110",'T':"11111 00100 00100 00100 00100 00100 00100",
 'U':"10001 10001 10001 10001 10001 10001 01110",'V':"10001 10001 10001 10001 10001 01010 00100",
 'W':"10001 10001 10001 10101 10101 11011 10001",'X':"10001 10001 01010 00100 01010 10001 10001",
 'Y':"10001 10001 01010 00100 00100 00100 00100",'Z':"11111 00001 00010 00100 01000 10000 11111",
 '0':"01110 10001 10011 10101 11001 10001 01110",'1':"00100 01100 00100 00100 00100 00100 01110",
 '2':"01110 10001 00001 00110 01000 10000 11111",'3':"11110 00001 00001 01110 00001 00001 11110",
 '4':"00010 00110 01010 10010 11111 00010 00010",'5':"11111 10000 11110 00001 00001 10001 01110",
 '6':"01110 10000 10000 11110 10001 10001 01110",'7':"11111 00001 00010 00100 01000 01000 01000",
 '8':"01110 10001 10001 01110 10001 10001 01110",'9':"01110 10001 10001 01111 00001 00001 01110",
}

def text(x, y, s, size=14, fill=None, extra=""):
    fill = fill or TXT
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" {extra}>{escape(s)}</text>'

def card(h, title, body):
    dots = "".join(f'<circle cx="{26+i*16}" cy="24" r="5" fill="{c}"/>' for i, c in enumerate([ACC, ACC2, LINE]))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" '
            f'font-family="Consolas, Menlo, DejaVu Sans Mono, monospace">'
            '<style>.fade{animation:in .6s ease both}@keyframes in{from{opacity:0}}'
            '.blink{animation:b 1s steps(1) infinite}@keyframes b{50%{opacity:0}}</style>'
            f'<rect x="1" y="1" width="{W-2}" height="{h-2}" rx="14" fill="{BG}" stroke="{LINE}" stroke-width="2"/>'
            f'<rect x="20" y="1" width="{W-40}" height="2" fill="{ACC}"/>{dots}'
            f'{text(84, 29, title, 13, DIM)}{body}</svg>')

def rain(h):
    random.seed(3)
    out = ""
    for x in range(20, W - 20, 26):
        dur, delay = random.uniform(4, 9), random.uniform(-9, 0)
        drop = "".join(f'<rect x="{x}" y="{i*11}" width="6" height="6" fill="{ACC}" opacity="{0.03+i*0.035:.2f}"/>' for i in range(8))
        out += (f'<g transform="translate(0,{random.randint(0, h-90)})">{drop}<animateTransform attributeName="transform" '
                f'type="translate" from="0 -90" to="0 {h}" dur="{dur:.1f}s" begin="{delay:.1f}s" repeatCount="indefinite"/></g>')
    return f'<clipPath id="r"><rect x="2" y="44" width="{W-4}" height="{h-46}"/></clipPath><g clip-path="url(#r)" opacity="0.5">{out}</g>'

def avatar(x0, y0, size):
    n, cells = 40, []
    if os.path.exists(PHOTO):
        from PIL import Image, ImageOps
        img = ImageOps.fit(ImageOps.exif_transpose(Image.open(PHOTO)).convert("L"), (n, n))
        img = ImageOps.autocontrast(img)
        for r in range(n):
            for c in range(n):
                v = img.getpixel((c, r))
                if v > 35: cells.append((c, r, ACC, v / 255))
    else:  # pixel developer with headphones
        for r in range(n):
            for c in range(n):
                dx = c - 19.5
                head = (dx/8.5)**2 + ((r-15)/10)**2 <= 1
                body = r >= 27 and (dx/17)**2 + ((r-40)/13)**2 <= 1
                band = r <= 15 and 90 <= dx*dx + (r-15)**2 <= 135
                cups = 8 <= abs(dx) <= 12 and 13 <= r <= 21
                glasses = 13 <= r <= 16 and 1 <= abs(dx) <= 7 and (r in (13, 16) or abs(dx) in (1.5, 6.5))
                if cups or band: cells.append((c, r, ACC2, 1))
                elif glasses: cells.append((c, r, TXT, 1))
                elif head: cells.append((c, r, ACC, 0.35 if r < 10 else 0.6))
                elif body: cells.append((c, r, ACC, 0.3 if abs(dx) > 3 else 0.9))
    p = size / n
    out = "".join(f'<rect x="{x0+c*p:.1f}" y="{y0+r*p:.1f}" width="{p-1:.1f}" height="{p-1:.1f}" fill="{f}" opacity="{o:.2f}"/>' for c, r, f, o in cells)
    for cx, cy, sx, sy in [(x0-8, y0-8, 1, 1), (x0+size+8, y0-8, -1, 1), (x0-8, y0+size+8, 1, -1), (x0+size+8, y0+size+8, -1, -1)]:
        out += f'<path d="M{cx} {cy+18*sy}V{cy}H{cx+18*sx}" fill="none" stroke="{ACC}" stroke-width="2"/>'
    out += (f'<rect x="{x0}" y="{y0}" width="{size}" height="2" fill="{ACC2}" opacity="0.7">'
            f'<animate attributeName="y" values="{y0};{y0+size};{y0}" dur="4s" repeatCount="indefinite"/></rect>')
    return out

def header():
    x = 310 if AVATAR else 40
    name = [c for c in NAME.upper() if c in FONT or c == " "]
    cols = sum(4 if c == " " else 6 for c in name) - 1
    cell = min(14 if AVATAR else 22, (W - x - 40) / cols)
    dy = 0 if AVATAR else int(7 * cell) - 98   # push the text below a taller name
    h = 350 + dy
    out = rain(h) + (avatar(40, 72, 232) if AVATAR else "")
    out += text(x, 82, f"$ whoami --profile  ~/{USERNAME}", 14, DIM)
    random.seed(7)
    nx = x if AVATAR else (W - cols * cell) / 2
    col = 0
    for c in name:
        if c != " ":
            for r, row in enumerate(FONT[c].split()):
                for i, bit in enumerate(row):
                    if bit == "1":
                        fill = random.choice([ACC, ACC, ACC2])
                        px, py = nx + (col+i)*cell, 104 + r*cell
                        dx = random.uniform(30, W-50) - px      # where this pixel flies to
                        dy_ = random.uniform(50, 96 + 7*cell) - py
                        move = ('dur="8s" repeatCount="indefinite" calcMode="spline" keyTimes="0;0.22;0.72;0.92;1" '
                                'keySplines="0.2 0.8 0.2 1;0 0 1 1;0.7 0 0.8 0.2;0 0 1 1"')
                        away = f"{dx:.0f} {dy_:.0f}"
                        out += (f'<rect x="{px:.1f}" y="{py:.1f}" width="{cell-2:.1f}" height="{cell-2:.1f}" rx="2" fill="{fill}">'
                                f'<animateTransform attributeName="transform" type="translate" values="{away};0 0;0 0;{away};{away}" {move}/>'
                                f'<animate attributeName="opacity" values="0.25;1;1;0.25;0.25" {move}/></rect>')
        col += 4 if c == " " else 6
    out += text(x, 236+dy, ROLE, 16, TXT, 'font-weight="bold"')
    out += text(x, 262+dy, LOCATION, 13, DIM)
    n, each = len(ROLES), 3
    for i, role in enumerate(ROLES):
        a, b = i / n, (i + 1) / n
        times = f"0;{a:.3f};{a+0.6/n:.3f};{b-0.001:.3f};{b:.3f};1" if i else f"0;0;{0.6/n:.3f};{b-0.001:.3f};{b:.3f};1"
        wd = len(role) * 10 + 4
        out += (f'<clipPath id="t{i}"><rect x="{x+18}" y="{278+dy}" height="26" width="{wd}">'
                f'<animate attributeName="width" values="0;0;{wd};{wd};0;0" keyTimes="{times}" dur="{n*each}s" repeatCount="indefinite"/>'
                f'</rect></clipPath>'
                f'<g opacity="{1 if i == 0 else 0}"><animate attributeName="opacity" calcMode="discrete" '
                f'values="{";".join("1" if k == i else "0" for k in range(n))}" dur="{n*each}s" repeatCount="indefinite"/>'
                f'<g clip-path="url(#t{i})">' + text(x+18, 297+dy, role, 16, ACC, f'textLength="{len(role)*9.6:.0f}"') + '</g></g>')
    out += text(x, 297+dy, ">", 16, ACC2)
    out += text(x, 330+dy, f'"{TAGLINE}"', 13, DIM, 'font-style="italic"')
    return card(h, "profile.sh", out)

def about():
    out = text(30, 74, '$ git log --graph --oneline --decorate', 14, ACC)
    random.seed(11)
    last = 112 + (len(ABOUT) - 1) * 40
    out += f'<path d="M44 108V{last}" stroke="{ACC}" stroke-width="2"/>'
    out += (f'<circle cx="44" cy="{last}" r="4" fill="{TXT}"><animate attributeName="cy" values="{last};108" dur="3s" repeatCount="indefinite"/></circle>')
    for i, (k, v) in enumerate(ABOUT):
        y = 108 + i * 40
        sha = f"{random.randrange(16**7):07x}"
        tag = "HEAD -> " + k if i == 0 else k
        tw = len(tag) * 8 + 20
        out += (f'<g class="fade" style="animation-delay:{i*0.4:.1f}s">'
                f'<rect x="66" y="{y-16}" width="{W-96}" height="32" rx="6" fill="{PANEL}"/>'
                f'<circle cx="44" cy="{y}" r="7" fill="{ACC if i % 2 == 0 else ACC2}"/>'
                + text(78, y+5, sha, 13, DIM)
                + f'<rect x="150" y="{y-11}" width="{tw}" height="22" rx="5" fill="none" stroke="{ACC}"/>'
                + text(150+tw/2, y+4, tag, 12, ACC, 'text-anchor="middle"')
                + text(166+tw, y+5, v, 14) + '</g>')
    return card(last + 40, "about_me : git log", out)

def stack():
    out, y, n = "", 66, 0
    total = sum(map(len, STACK.values()))
    for group, items in STACK.items():
        out += text(30, y + 20, f"> {group} ({len(items)})", 13, DIM)
        x = 190
        for item in items:
            w = len(item) * 9 + 44
            if x + w > W - 30: x, y = 190, y + 42
            out += (f'<g class="fade" style="animation-delay:{n*0.08:.2f}s">'
                    f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="6" fill="{PANEL}" stroke="{LINE}">'
                    f'<animate attributeName="stroke" values="{LINE};{ACC};{LINE};{LINE}" keyTimes="0;0.05;0.12;1" '
                    f'dur="6s" begin="{n*0.25:.2f}s" repeatCount="indefinite"/></rect>'
                    f'<rect x="{x+11}" y="{y+11}" width="8" height="8" fill="{ACC if n % 2 else ACC2}"/>'
                    + text(x + 26, y + 20, item, 14) + '</g>')
            x, n = x + w + 12, n + 1
        y += 46
    out += text(W-30, 29, f"{total}/{total} loaded", 12, ACC, 'text-anchor="end"')
    return card(y + 12, "tech_stack", out)

def projects():
    out = ""
    for i, (name, desc, tech, _) in enumerate(PROJECTS):
        x, y = 30 + (i % 2) * 428, 54 + (i // 2) * 128
        out += (f'<g class="fade" style="animation-delay:{i*0.2:.1f}s">'
                f'<rect x="{x}" y="{y}" width="412" height="112" rx="10" fill="{PANEL}" stroke="{LINE}"/>'
                f'<rect x="{x}" y="{y+12}" width="3" height="24" fill="{ACC}"/>'
                + text(x+16, y+30, name, 16, TXT, 'font-weight="bold"')
                + text(x+16, y+62, desc[:54], 12, DIM)
                + text(x+16, y+94, tech, 12, ACC2) + '</g>')
    return card(60 + (len(PROJECTS) + 1) // 2 * 128, "featured_projects", out)

def fetch():
    if os.environ.get("DEMO"):  # preview only
        random.seed(5); today = datetime.date.today()
        days = [(str(today - datetime.timedelta(370 - i)), random.choice([0,0,0,1,2,3,4,6,9,14])) for i in range(371)]
        return dict(days=days, commits=412, prs=37, issues=12, stars=28, repos=19,
                    langs={"Java": 40, "JavaScript": 30, "Python": 20, "CSS": 10})
    token = os.environ.get("GITHUB_TOKEN")
    if not token: return None
    q = """query($u:String!){user(login:$u){
      repositories(ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC,first:100){totalCount nodes{stargazerCount
        languages(first:10){edges{size node{name}}}}}
      pullRequests{totalCount} issues{totalCount}
      contributionsCollection{totalCommitContributions contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}"""
    req = urllib.request.Request("https://api.github.com/graphql",
        json.dumps({"query": q, "variables": {"u": USERNAME}}).encode(), {"Authorization": f"bearer {token}"})
    u = json.load(urllib.request.urlopen(req))["data"]["user"]
    langs = {}
    for r in u["repositories"]["nodes"]:
        for e in r["languages"]["edges"]:
            langs[e["node"]["name"]] = langs.get(e["node"]["name"], 0) + e["size"]
    c = u["contributionsCollection"]
    return dict(days=[(d["date"], d["contributionCount"]) for w in c["contributionCalendar"]["weeks"] for d in w["contributionDays"]],
                commits=c["totalCommitContributions"], prs=u["pullRequests"]["totalCount"], issues=u["issues"]["totalCount"],
                stars=sum(r["stargazerCount"] for r in u["repositories"]["nodes"]),
                repos=u["repositories"]["totalCount"], langs=langs)

DATA = fetch()
WAIT = "waiting for first sync: run the profile workflow"

def stats():
    d = DATA
    out = ""
    items = [("commits (1y)", "commits"), ("pull requests", "prs"), ("issues", "issues"), ("stars", "stars"), ("public repos", "repos")]
    for i, (label, k) in enumerate(items):
        x = 30 + i * 171
        out += (f'<rect x="{x}" y="52" width="156" height="78" rx="10" fill="{PANEL}" stroke="{LINE}"/>'
                + text(x+78, 92, str(d[k]) if d else "--", 28, ACC, 'text-anchor="middle" font-weight="bold"')
                + text(x+78, 116, label, 12, DIM, 'text-anchor="middle"'))
    out += text(30, 162, "> languages", 13, DIM)
    top = sorted(d["langs"].items(), key=lambda t: -t[1])[:5] if d else []
    total = sum(v for _, v in top) or 1
    x, lx = 30.0, 30
    colors = [ACC, ACC2, "#a78bfa", "#fbbf24", "#f472b6"]
    out += f'<rect x="30" y="174" width="840" height="12" rx="6" fill="{PANEL}"/>'
    for (name, v), c in zip(top, colors):
        w = 840 * v / total
        label = f"{name} {100*v/total:.0f}%"
        out += f'<rect x="{x:.1f}" y="174" width="{w:.1f}" height="12" fill="{c}"/><rect x="{lx}" y="200" width="9" height="9" fill="{c}"/>' + text(lx+15, 209, label, 12)
        x, lx = x + w, lx + len(label) * 8 + 40
    if not d: out += text(30, 209, WAIT, 12, DIM)
    return card(228, "github_stats", out)

def shade(color, f):
    return "#" + "".join(f"{int(int(color[i:i+2], 16) * f):02x}" for i in (1, 3, 5))

def skyline():
    if not DATA: return card(120, "contribution_skyline", text(30, 80, WAIT, 13, DIM))
    days = DATA["days"]
    peak = max(n for _, n in days) or 1
    total = sum(n for _, n in days)
    best = run = 0
    for _, n in days:
        run = run + 1 if n else 0
        best = max(best, run)
    cur = 0
    for _, n in reversed(days if days[-1][1] else days[:-1]):
        if not n: break
        cur += 1
    cells = []
    first = datetime.date.fromisoformat(days[0][0])
    for date, n in days:
        k = (datetime.date.fromisoformat(date) - first).days + (first.weekday() + 1) % 7
        cells.append((k // 7, k % 7, n))
    a, b, ox, oy = 13.5, 6.2, 135, 130
    out = ""
    for w, dy, n in sorted(cells, key=lambda c: c[0] + c[1]):
        x, y = ox + (w - dy) * a, oy + (w + dy) * b
        h = 3 + (n / peak) * 70
        top = ACC if n else LINE
        out += (f'<g class="fade" style="animation-delay:{w*0.03:.2f}s">'
                f'<path d="M{x-a+1} {y-h}L{x} {y+b-1-h}V{y+b-1}L{x-a+1} {y}Z" fill="{shade(top, .55)}"/>'
                f'<path d="M{x+a-1} {y-h}L{x} {y+b-1-h}V{y+b-1}L{x+a-1} {y}Z" fill="{shade(top, .35)}"/>'
                f'<path d="M{x} {y-b+1-h}L{x+a-1} {y-h}L{x} {y+b-1-h}L{x-a+1} {y-h}Z" fill="{top}"/></g>')
    for i, (label, v) in enumerate([("contributions", total), ("current streak", cur), ("longest streak", best)]):
        y = 70 + i * 52
        out += text(W-30, y+12, str(v), 26, ACC, 'text-anchor="end" font-weight="bold"') + text(W-30, y+30, label, 12, DIM, 'text-anchor="end"')
    note = "sample data" if os.environ.get("DEMO") else "last 12 months"
    out += text(30, 500, note, 12, DIM)
    return card(520, "contribution_skyline", out)

def button(label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="210" height="52" font-family="Consolas, Menlo, monospace">'
            f'<rect x="1" y="1" width="208" height="50" rx="10" fill="{BG}" stroke="{ACC}" stroke-width="2"/>'
            + text(105, 32, f"> {label}", 16, TXT, 'text-anchor="middle"') + '</svg>')

def footer():
    out = text(30, 74, "$ git push origin main", 14, ACC) + text(30, 100, "Everything up-to-date. Thanks for visiting!", 14)
    out += f'<rect class="blink" x="400" y="87" width="9" height="16" fill="{ACC}"/>'
    return card(122, "exit", out)

def save(name, body):
    open(f"assets/{name}.svg", "w", encoding="utf-8").write(body)

os.makedirs("assets", exist_ok=True)
links = {k: v for k, v in LINKS.items() if v}
if not links: links = {"GitHub": f"https://github.com/{USERNAME}"}
cards = [("banner", header), ("about", about), ("stack", stack), ("stats", stats),
         ("skyline", skyline), ("projects", projects), ("footer", footer)]
for theme, colors in THEMES.items():
    globals().update(colors)
    for name, fn in cards: save(f"{name}-{theme}", fn())
    for label in links: save(f"{label.lower()}-{theme}", button(label))
    if not os.path.exists(f"assets/snake-{theme}.svg"):
        save(f"snake-{theme}", card(100, "snake", text(30, 70, WAIT, 13, DIM)))

def pic(name, alt, width="100%"):
    alt = escape(alt, {chr(34): "&quot;"})
    return (f'<picture><source media="(prefers-color-scheme: light)" srcset="./assets/{name}-light.svg" />'
            f'<img src="./assets/{name}-dark.svg" width="{width}" alt="{alt}" /></picture>')

repo_links = " &nbsp; ".join(f'<a href="{u}">{escape(n)} ↗</a>' for n, _, _, u in PROJECTS if u)
open("README.md", "w", encoding="utf-8").write("\n\n".join(x for x in [
    '<div align="center">',
    pic("banner", f"{NAME}: {ROLE}. {LOCATION}"),
    pic("about", "About me: " + "; ".join(v for _, v in ABOUT)),
    pic("stack", "Tech stack: " + ", ".join(i for g in STACK.values() for i in g)),
    pic("stats", "GitHub statistics and most used languages"),
    pic("skyline", "3D contribution skyline with streaks"),
    pic("snake", "Snake eating the contribution graph"),
    pic("projects", "Projects: " + "; ".join(f"{a} - {b}" for a, b, _, _ in PROJECTS)),
    repo_links,
    " ".join(f'<a href="{u}">{pic(k.lower(), k, "23%")}</a>' for k, u in links.items()),
    pic("footer", "Thanks for visiting"),
    "</div>\n"] if x))

os.makedirs(".github/workflows", exist_ok=True)
open(".github/workflows/profile.yml", "w").write("""name: profile
on:
  schedule:
    - cron: "0 0 * * *"
  workflow_dispatch:
  push:
    paths: [make_profile.py]
permissions:
  contents: write
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: Platane/snk/svg-only@v3
        with:
          github_user_name: ${{ github.repository_owner }}
          outputs: |
            assets/snake-dark.svg?palette=github-dark&color_snake=#2ee6c5
            assets/snake-light.svg?color_snake=#0b8f7a
      - run: python3 make_profile.py
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
      - run: |
          git config user.name "github-actions[bot]"
          git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
          git add README.md assets
          git diff --cached --quiet || (git commit -m "update profile" && git push)
""")

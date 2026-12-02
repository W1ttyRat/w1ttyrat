# Generates the static sticker-style SVGs (banner, project cards, website card, badges, stack) in assets/.
import os
from xml.sax.saxutils import escape

INK, CREAM = "#1B1B1F", "#FFF4D6"
PINK, MINT, YELLOW, BLUE, CORAL, LILAC = "#FF8FB1", "#7FE0B5", "#FFE14D", "#8FC1FF", "#FF9F68", "#C9A8FF"
FONT = "ui-monospace,SFMono-Regular,Consolas,'Liberation Mono',Menlo,monospace"
CW = 0.6  # monospace glyph width as a fraction of font size
ROOT = os.path.join(os.path.dirname(__file__), "..", "assets")


def svg(w, h, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(label)}"><g font-family="{FONT}">{body}</g></svg>')


def sticker(x, y, w, h, fill, r=12, off=5):
    """Rounded rect with ink outline and a hard offset shadow."""
    return (f'<rect x="{x+off}" y="{y+off}" width="{w}" height="{h}" rx="{r}" fill="{INK}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{INK}" stroke-width="3"/>')


def pill(x, y, text, fill, color=INK, size=12, off=3):
    w = round(len(text) * size * CW + 22)
    return (f'<rect x="{x+off}" y="{y+off}" width="{w}" height="24" rx="12" fill="{INK}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="24" rx="12" fill="{fill}" stroke="{INK}" stroke-width="2.5"/>'
            f'<text x="{x+w/2}" y="{y+16.5}" font-size="{size}" font-weight="700" fill="{color}" text-anchor="middle">{escape(text)}</text>'), w


def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)


# name, title, two description lines, tags, color, tilt
CARDS = [
    ("desktop-hub", "Desktop Hub", ["Windows HUD for my projects, with a", "Claude session per project."], ["Electron", "React", "TypeScript"], PINK, -1.2),
    ("roll-and-ruin", "Roll & Ruin", ["Dice-board roguelite for Android.", "Art and sound generated in code."], ["Godot 4", "GDScript"], MINT, 1.0),
    ("ai-live2d-skill", "ai-live2d-skill", ["Claude skill: AI-generated character to a", "rigged Live2D model for desktop pets."], ["Python", "Krita", "Cubism"], BLUE, 0.8),
    ("Driftlands", "Driftlands", ["2D top-down sandbox about gathering,", "crafting and automation."], ["Godot 4", "GDScript"], YELLOW, -1.0),
    ("school-device-booking-app", "School device booking", ["Booking app for teachers to reserve", "school devices, with an admin role."], ["TypeScript", "PostgreSQL"], CORAL, -0.8),
    ("gladiatus", "Arena RPG", ["Text-based browser RPG. Fights run on the", "server and replay round by round."], ["React", "Express", "PostgreSQL"], LILAC, 1.2),
    ("LibraryManagement", "Library Management", ["Full-stack system for managing books,", "members and loans."], ["Spring Boot", "React", "Java"], MINT, 0.9),
    ("Tarkvara-Projekt", "Inspection booking system", ["Booking app for vehicle inspections,", "built in a team of three."], ["JavaScript", "Node.js", "PostgreSQL"], PINK, -1.1),
]


def card(title, lines, tags, color, tilt):
    w, h = 400, 150
    body = [sticker(12, 12, 366, 118, color, r=10, off=6)]
    body.append(f'<text x="30" y="46" font-size="17" font-weight="700" fill="{INK}">{escape(title)}</text>')
    for i, line in enumerate(lines):
        body.append(f'<text x="30" y="{70+i*18}" font-size="12.5" fill="{INK}">{escape(line)}</text>')
    x = 30
    for t in tags:
        p, tw = pill(x, 98, t, INK, YELLOW, size=11, off=0)
        body.append(p)
        x += tw + 8
    tape = f'<rect x="165" y="2" width="70" height="20" fill="{YELLOW}" fill-opacity=".85" stroke="{INK}" stroke-width="1.5" transform="rotate(-3 200 12)"/>'
    return svg(w, h, f'<g transform="rotate({tilt} 200 75)">{"".join(body)}{tape}</g>', title)


for name, title, lines, tags, color, tilt in CARDS:
    write(f"cards/{name}.svg", card(title, lines, tags, color, tilt))


# Website card
web = [sticker(10, 10, 770, 84, PINK, r=14, off=6),
       f'<text x="36" y="46" font-size="19" font-weight="700" fill="{INK}">See all my projects and coursework</text>',
       f'<text x="36" y="72" font-size="13" fill="{INK}">More on my portfolio site</text>']
p, _ = pill(570, 40, "w1ttyrat.github.io  →", YELLOW, size=12)
web.append(p)
write("website.svg", svg(800, 108, "".join(web), "See all my projects and coursework at w1ttyrat.github.io"))


# Banner
rat = (f'<path d="M788 184 C836 194 846 150 822 130 C808 117 836 100 852 114" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>'
       f'<path d="M788 184 C836 194 846 150 822 130 C808 117 836 100 852 114" fill="none" stroke="{PINK}" stroke-width="4" stroke-linecap="round"/>'
       f'<g stroke="{INK}" stroke-width="3.5"><ellipse cx="735" cy="176" rx="60" ry="32" fill="{LILAC}"/>'
       f'<ellipse cx="682" cy="156" rx="30" ry="23" fill="{LILAC}"/>'
       f'<circle cx="690" cy="134" r="14" fill="{PINK}"/><circle cx="656" cy="164" r="5" fill="{PINK}"/>'
       f'<ellipse cx="700" cy="208" rx="14" ry="5" fill="{LILAC}"/><ellipse cx="768" cy="208" rx="14" ry="5" fill="{LILAC}"/></g>'
       f'<circle cx="672" cy="152" r="3.5" fill="{INK}"/>')
tags = [("ba comp sci", MINT, -3), ("tallinn", YELLOW, 2), ("godot", BLUE, -2), ("claude tools", CORAL, 3)]
tag_svg, x = [], 48
for t, c, rot in tags:
    p, tw = pill(x, 190, t, c, size=12)
    tag_svg.append(f'<g transform="rotate({rot} {x+tw/2} 202)">{p}</g>')
    x += tw + 14
banner = (sticker(8, 8, 878, 214, CREAM, r=16, off=6)
          + f'<text x="48" y="62" font-size="16" fill="#7C8F94">$ whoami</text>'
          + f'<text x="54" y="162" font-size="96" font-weight="700" fill="{PINK}" textLength="461" lengthAdjust="spacing">w1ttyrat</text>'
          + f'<text x="48" y="156" font-size="96" font-weight="700" fill="{INK}" textLength="461" lengthAdjust="spacing">w1ttyrat</text>'
          + f'<rect x="530" y="86" width="38" height="68" fill="{YELLOW}" stroke="{INK}" stroke-width="3">'
          + '<animate attributeName="opacity" values="1;1;0;0;1" keyTimes="0;0.5;0.5;0.95;1" dur="1.2s" repeatCount="indefinite"/></rect>'
          + rat + "".join(tag_svg))
write("banner.svg", svg(900, 232, banner, "w1ttyrat, BA computer science student in Tallinn"))


# Badges
for name, label, color in [("email", "Email me", YELLOW), ("linkedin", "LinkedIn", BLUE), ("website", "Website", MINT)]:
    p, w = pill(2, 2, label, color, size=13)
    write(f"badges/{name}.svg", svg(w + 8, 32, p, label))


# Stack
STACK = [("Languages", ["JavaScript", "TypeScript", "Java", "Python", "GDScript", "C++", "SQL", "HTML", "CSS"]),
         ("Frontend", ["React", "Next.js", "Vite", "Material UI", "EJS", "Electron"]),
         ("Backend", ["Node.js", "Express", "Spring Boot", "Django", "WebSockets", "Stripe Checkout"]),
         ("Data", ["PostgreSQL", "Supabase", "SQLite", "NumPy", "Pandas"]),
         ("Tools", ["Git and GitHub", "Docker", "AWS", "Godot 4", "Claude Code", "Claude Agent SDK"])]
cols = [PINK, MINT, YELLOW, BLUE, CORAL, LILAC]
h = 28 + len(STACK) * 40
body, n = [sticker(8, 8, 778, h - 16, CREAM, r=14, off=5)], 0
for i, (cat, items) in enumerate(STACK):
    y = 28 + i * 40
    body.append(f'<text x="30" y="{y+17}" font-size="13" font-weight="700" fill="{INK}">{cat}</text>')
    x = 130
    for it in items:
        p, w = pill(x, y, it, cols[n % len(cols)], size=12)
        body.append(p)
        x += w + 10
        n += 1
alt = "; ".join(f"{c}: {', '.join(i)}" for c, i in STACK)
write("stack.svg", svg(800, h, "".join(body), alt))

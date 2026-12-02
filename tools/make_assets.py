"""Static SVG assets for the GitHub profile README.

Run:  python tools/make_assets.py
Every SVG in assets/ (except assets/generated/) is written by this script,
so edit the texts and colours here, never the SVG files by hand.
"""
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"

# ---------------------------------------------------------------- palette
BG = "#0b0e15"
CARD_TOP, CARD_BOT = "#151a27", "#11151f"
LINE = "#232a3b"
TEXT = "#eceaf5"
SOFT = "#b5bbcf"
MUTED = "#7b8399"
BLUE = "#7aa2ff"     # defence
VIOLET = "#a78bfa"   # purple team / AI
RED = "#ff7b93"      # offence
TEAL = "#5fe0c4"     # social / growth
AMBER = "#f5c27a"

SANS = "'Segoe UI Variable','Segoe UI',system-ui,-apple-system,'Helvetica Neue',Arial,sans-serif"
MONO = "'Cascadia Code',Consolas,'SF Mono','Courier New',monospace"
W = 1200

# ---------------------------------------------------------------- content
NAME = "Lütfi Ülger"
ROLE = "Founder @ Merlger Co. · AI · Social Media · Cybersecurity"
CHIPS = [("AI engineering", VIOLET), ("Purple team", RED), ("Social media", TEAL)]

ABOUT = [
    "I'm Lütfi, founder of Merlger Co., a technology studio built on three pillars:",
    "artificial intelligence, social media and cybersecurity. I come from business and",
    "finance (former CEO at a family company), and I now build toward AI engineering",
    "and purple-team security, so the studio can both automate work and defend it.",
]

PRINCIPLES = [
    ("Permission first", "No scan, no test, no probe without a written scope.", BLUE),
    ("AI as a coach", "Tools speed me up; they never learn in my place.", VIOLET),
    ("Honest plans", "Measure weekly, write the honest note, adjust.", TEAL),
]

FOCUS = [
    ("AI engineering", "52-week path: Python, LLM APIs, RAG, agents, evaluation", VIOLET),
    ("Purple team · tier 1", "Security+ and eJPT, home lab with Kali, AD and Wazuh", RED),
    ("Merlger Co.", "AI knowledge base, research and reporting automation", TEAL),
    ("Daily driver", "Claude Code + Obsidian second brain for plans and code", AMBER),
]

CARDS = [
    ("card-ai", "Artificial Intelligence", "PILLAR 01", VIOLET,
     ["Knowledge bases on company docs", "Research & reporting automation", "Agents with human approval"]),
    ("card-social", "Social Media", "PILLAR 02", TEAL,
     ["Brand identity & content systems", "Campaign and growth workflows", "Account security built in"]),
    ("card-security", "Cybersecurity", "PILLAR 03", RED,
     ["SMB security health checks", "M365 / Workspace hardening", "SPF · DKIM · DMARC setup"]),
]

STACK = [
    ("Python", "#4b8bbe"), ("Claude Code", "#d97757"), ("LLM APIs", VIOLET), ("Git", "#f05033"),
    ("GitHub", "#c9d1d9"), ("Linux", AMBER), ("Kali Linux", "#557cf2"), ("Wazuh", "#3fb5d6"),
    ("Active Directory", BLUE), ("Node.js", "#68a063"), ("Obsidian", "#8b6cef"), ("Markdown", SOFT),
]

MILESTONES = [
    ("Mar 2027", "AI knowledge base v1", VIOLET),
    ("May 2027", "CompTIA Security+", RED),
    ("Sep 2027", "IELTS 6.5", AMBER),
    ("Oct 2027", "Merlger Co. opens", TEAL),
    ("Nov 2027", "AI operations assistant", BLUE),
]

FOOTER = "Defend first. Automate the rest."

BUTTONS = [
    ("btn-github", "GitHub", "github"),
    ("btn-linkedin", "LinkedIn", "linkedin"),
    ("btn-mail", "E-mail", "mail"),
]

SECTIONS = [
    ("h-about", "01", "About"),
    ("h-focus", "02", "Current focus"),
    ("h-pillars", "03", "Merlger Co. pillars"),
    ("h-activity", "04", "Activity"),
    ("h-stack", "05", "Toolbox"),
    ("h-roadmap", "06", "Roadmap"),
    ("h-connect", "07", "Connect"),
]


# ---------------------------------------------------------------- helpers
def text_w(s, size, weight=400):
    """Rough width of a string in the sans font, good enough for pill sizing."""
    narrow = set("iljtfrI.,:;|!' ·")
    wide = set("mwMWOQGD@%")
    w = 0.0
    for ch in s:
        if ch in narrow:
            w += 0.30
        elif ch in wide:
            w += 0.82
        elif ch.isupper():
            w += 0.64
        else:
            w += 0.53
    return w * size * (1.04 if weight >= 600 else 1.0)


def t(x, y, s, size=16, fill=TEXT, weight=400, font=SANS, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{fill}" '
            f'font-weight="{weight}" text-anchor="{anchor}" {extra}>{escape(s)}</text>')


def svg(w, h, body, defs="", label=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(label)}"><defs>{defs}</defs>{body}</svg>\n')


GRAD = (f'<linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{BLUE}"/>'
        f'<stop offset=".5" stop-color="{VIOLET}"/><stop offset="1" stop-color="{RED}"/></linearGradient>')
CARDG = (f'<linearGradient id="card" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{CARD_TOP}"/>'
         f'<stop offset="1" stop-color="{CARD_BOT}"/></linearGradient>')
BLUR = '<filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="46"/></filter>'


def panel(w, h, r=20):
    return (f'<rect width="{w}" height="{h}" rx="{r}" fill="url(#card)"/>'
            f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="{r-.5}" fill="none" stroke="{LINE}"/>')


def pill(x, y, label, color, size=14, h=34):
    w = text_w(label, size, 500) + 46
    return (f'<rect x="{x}" y="{y}" width="{w:.1f}" height="{h}" rx="{h/2}" fill="{color}" fill-opacity=".10" '
            f'stroke="{color}" stroke-opacity=".40"/><circle cx="{x+18}" cy="{y+h/2}" r="3.5" fill="{color}"/>'
            + t(x + 30, y + h / 2 + 5, label, size, TEXT, 500)), w


def write(name, content):
    (OUT / f"{name}.svg").write_text(content, encoding="utf-8")


# ---------------------------------------------------------------- assets
def banner():
    h = 340
    blobs = [(180, 40, 190, BLUE, .24, (30, -18)), (720, 330, 200, VIOLET, .22, (-26, 16)),
             (1010, 70, 210, RED, .16, (24, -14)), (1120, 300, 150, TEAL, .14, None)]
    b = '<g clip-path="url(#c)">' + f'<rect width="{W}" height="{h}" fill="{BG}"/>'
    for cx, cy, r, col, op, mv in blobs:
        anim = ""
        if mv:
            anim = (f'<animateTransform attributeName="transform" type="translate" '
                    f'values="0 0;{mv[0]} {mv[1]};0 0" dur="14s" repeatCount="indefinite"/>')
        b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" opacity="{op}" filter="url(#blur)">{anim}</circle>'
    # faint grid
    for gx in range(0, W, 40):
        b += f'<line x1="{gx}" y1="0" x2="{gx}" y2="{h}" stroke="#ffffff" stroke-opacity=".025"/>'
    for gy in range(0, h, 40):
        b += f'<line x1="0" y1="{gy}" x2="{W}" y2="{gy}" stroke="#ffffff" stroke-opacity=".025"/>'
    b += "</g>"
    b += f'<rect x=".5" y=".5" width="{W-1}" height="{h-1}" rx="23.5" fill="none" stroke="{LINE}"/>'
    b += t(80, 96, "hello, I'm", 17, MUTED, font=MONO)
    b += t(78, 170, NAME, 66, TEXT, 600, extra='letter-spacing="-1"')
    b += '<rect x="82" y="192" width="64" height="3" rx="1.5" fill="url(#g)"/>'
    b += t(80, 226, ROLE, 19, SOFT)
    x = 80
    for label, col in CHIPS:
        p, w = pill(x, 258, label, col)
        b += p
        x += w + 12
    # shield emblem: red (offence) + blue (defence) = purple
    cx, cy = 945, 170
    for r, col, op in [(150, BLUE, .26), (112, VIOLET, .30), (76, RED, .32)]:
        b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-opacity="{op}" stroke-width="1.2"/>'
    b += (f'<circle cx="{cx}" cy="{cy}" r="150" fill="none" stroke="url(#g)" stroke-width="2" '
          f'stroke-dasharray="60 880" stroke-linecap="round"><animateTransform attributeName="transform" '
          f'type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="18s" repeatCount="indefinite"/></circle>')
    shield = (f"M{cx} {cy-44} L{cx+36} {cy-30} L{cx+36} {cy+2} C{cx+36} {cy+26} {cx+18} {cy+40} {cx} {cy+48} "
              f"C{cx-18} {cy+40} {cx-36} {cy+26} {cx-36} {cy+2} L{cx-36} {cy-30} Z")
    b += f'<path d="{shield}" fill="url(#g)" opacity=".9"/><path d="{shield}" fill="none" stroke="#fff" stroke-opacity=".3"/>'
    b += (f'<path d="M{cx-14} {cy+2} L{cx-3} {cy+13} L{cx+16} {cy-10}" fill="none" stroke="{BG}" '
          f'stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    for (dx, dy, r, col) in [(1068, 94, 5, TEAL), (826, 238, 4, BLUE), (1046, 262, 3.5, RED), (850, 84, 3, AMBER)]:
        b += f'<circle cx="{dx}" cy="{dy}" r="{r}" fill="{col}"/>'
    b += t(1110, 318, "MERLGER CO.", 12, MUTED, 600, MONO, "end", 'letter-spacing="3"')
    defs = BLUR + GRAD + f'<clipPath id="c"><rect width="{W}" height="{h}" rx="24"/></clipPath>'
    write("banner", svg(W, h, b, defs, f"{NAME}: {ROLE}"))


ICONS = {
    "github": ("M12 .5C5.7.5.5 5.7.5 12c0 5.1 3.3 9.4 7.9 10.9.6.1.8-.3.8-.6v-2c-3.2.7-3.9-1.5-3.9-1.5-.5-1.3-1.3-1.7"
               "-1.3-1.7-1-.7.1-.7.1-.7 1.2.1 1.8 1.2 1.8 1.2 1 1.8 2.8 1.3 3.5 1 .1-.8.4-1.3.7-1.6-2.6-.3-5.3-1.3-5.3-5.7"
               " 0-1.3.5-2.3 1.2-3.1-.1-.3-.5-1.5.1-3.1 0 0 1-.3 3.3 1.2a11.5 11.5 0 0 1 6 0C17.3 4.7 18.3 5 18.3 5c.7 1.6.3"
               " 2.8.1 3.1.8.8 1.2 1.8 1.2 3.1 0 4.4-2.7 5.4-5.3 5.7.4.4.8 1.1.8 2.2v3.3c0 .3.2.7.8.6A11.5 11.5 0 0 0 23.5"
               " 12C23.5 5.7 18.3.5 12 .5Z"),
    "linkedin": ("M20.4 20.5h-3.6v-5.6c0-1.3 0-3-1.8-3s-2.1 1.4-2.1 2.9v5.7H9.4V9h3.4v1.6h.1c.5-.9 1.6-1.8 3.4-1.8 3.6"
                 " 0 4.3 2.4 4.3 5.5v6.2ZM5.3 7.4a2.1 2.1 0 1 1 0-4.2 2.1 2.1 0 0 1 0 4.2ZM7.1 20.5H3.6V9h3.5v11.5Z"),
    "mail": ("M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1Zm1 2.3V17h16V7.3l-8 5.3-8-5.3ZM5.6"
             " 7l6.4 4.2L18.4 7H5.6Z"),
}


def button(name, label, icon):
    w, h = int(text_w(label, 16, 600) + 86), 52
    b = (f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="{(h-2)/2}" fill="url(#card)" stroke="{LINE}"/>'
         f'<g transform="translate(24 14)"><path d="{ICONS[icon]}" fill="{TEXT}"/></g>'
         + t(58, 32, label, 16, TEXT, 600)
         + f'<circle cx="{w-20}" cy="26" r="3" fill="url(#g)"/>')
    defs = (CARDG + GRAD)
    write(name, svg(w, h, b, defs, label))


def section(name, num, title):
    h = 84
    b = (t(0, 54, num, 15, MUTED, 500, MONO)
         + t(38, 56, title, 28, TEXT, 600, extra='letter-spacing="-.3"')
         + f'<rect x="38" y="68" width="44" height="3" rx="1.5" fill="url(#g)"/>'
         + f'<line x1="{60 + text_w(title, 28, 600)}" y1="46" x2="{W}" y2="46" stroke="{LINE}"/>')
    write(name, svg(W, h, b, GRAD, title))


def divider():
    b = (f'<line x1="0" y1="20" x2="{W}" y2="20" stroke="{LINE}"/>'
         f'<rect x="{W/2-40}" y="18.5" width="80" height="3" rx="1.5" fill="url(#g)"/>')
    write("divider", svg(W, 40, b, GRAD))


def about():
    h = 200
    b = panel(W, h)
    b += f'<rect x="40" y="42" width="3" height="{len(ABOUT)*30-4}" rx="1.5" fill="url(#g)"/>'
    for i, line in enumerate(ABOUT):
        b += t(66, 62 + i * 30, line, 19, SOFT if i else TEXT)
    b += t(W - 40, h - 28, "> whoami", 14, MUTED, 400, MONO, "end")
    write("about", svg(W, h, b, CARDG + GRAD, " ".join(ABOUT)))


def principles():
    h, gap = 150, 24
    cw = (W - 2 * gap) / 3
    b = ""
    for i, (title, desc, col) in enumerate(PRINCIPLES):
        x = i * (cw + gap)
        b += (f'<g transform="translate({x:.1f} 0)"><rect width="{cw:.1f}" height="{h}" rx="18" fill="url(#card)"/>'
              f'<rect x=".5" y=".5" width="{cw-1:.1f}" height="{h-1}" rx="17.5" fill="none" stroke="{LINE}"/>'
              f'<rect x="28" y="30" width="36" height="36" rx="10" fill="{col}" fill-opacity=".12" stroke="{col}" stroke-opacity=".45"/>'
              + t(46, 54, f"0{i+1}", 13, col, 600, MONO, "middle")
              + t(80, 55, title, 20, TEXT, 600)
              + t(28, 104, desc, 15, SOFT)
              + "</g>")
    write("principles", svg(W, h, b, CARDG, "; ".join(f"{a}: {d}" for a, d, _ in PRINCIPLES)))


def focus():
    row = 64
    h = len(FOCUS) * row + 36
    b = panel(W, h)
    for i, (title, desc, col) in enumerate(FOCUS):
        y = 18 + i * row
        if i:
            b += f'<line x1="40" y1="{y}" x2="{W-40}" y2="{y}" stroke="{LINE}" stroke-opacity=".7"/>'
        b += (f'<circle cx="52" cy="{y+32}" r="6" fill="{col}"/><circle cx="52" cy="{y+32}" r="12" fill="none" '
              f'stroke="{col}" stroke-opacity=".35"/>'
              + t(80, y + 38, title, 19, TEXT, 600)
              + t(360, y + 38, desc, 17, SOFT)
              + t(W - 40, y + 38, "in progress", 13, col, 500, MONO, "end"))
    write("focus", svg(W, h, b, CARDG, "; ".join(f"{a}: {d}" for a, d, _ in FOCUS)))


def card(name, title, tag, col, items):
    w, h = 380, 250
    b = panel(w, h, 18)
    b += f'<circle cx="{w-30}" cy="30" r="90" fill="{col}" opacity=".16" filter="url(#blur)"/>'
    b += t(28, 44, tag, 12, col, 600, MONO, extra='letter-spacing="2"')
    b += t(28, 82, title, 24, TEXT, 600, extra='letter-spacing="-.3"')
    b += f'<rect x="28" y="96" width="40" height="3" rx="1.5" fill="{col}"/>'
    for i, it in enumerate(items):
        y = 140 + i * 32
        b += f'<path d="M30 {y-5} l5 5 l9 -10" fill="none" stroke="{col}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
        b += t(56, y, it, 15, SOFT)
    defs = CARDG + '<filter id="blur" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="40"/></filter>'
    write(name, svg(w, h, b, defs, f"{title}: " + ", ".join(items)))


def stack():
    pad, gap, ph = 36, 12, 40
    rows, x, y = [], pad, pad
    items = []
    for label, col in STACK:
        w = text_w(label, 15, 500) + 48
        if x + w > W - pad:
            x, y = pad, y + ph + gap
        items.append((x, y, w, label, col))
        x += w + gap
    h = y + ph + pad
    b = panel(W, h)
    for x, y, w, label, col in items:
        b += (f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ph}" rx="12" fill="{col}" fill-opacity=".08" '
              f'stroke="{col}" stroke-opacity=".35"/><circle cx="{x+20:.1f}" cy="{y+ph/2}" r="4" fill="{col}"/>'
              + t(round(x + 33, 1), y + 26, label, 15, TEXT, 500))
    write("stack", svg(W, h, b, CARDG, "Toolbox: " + ", ".join(s for s, _ in STACK)))


def roadmap():
    h = 190
    b = panel(W, h)
    x0, x1, ly = 110, W - 110, 92
    b += f'<line x1="{x0}" y1="{ly}" x2="{x1}" y2="{ly}" stroke="{LINE}" stroke-width="2"/>'
    b += (f'<line x1="{x0}" y1="{ly}" x2="{x1}" y2="{ly}" stroke="url(#g)" stroke-width="2" stroke-dasharray="6 10">'
          f'<animate attributeName="stroke-dashoffset" from="32" to="0" dur="1.6s" repeatCount="indefinite"/></line>')
    n = len(MILESTONES)
    for i, (date, label, col) in enumerate(MILESTONES):
        x = x0 + i * (x1 - x0) / (n - 1)
        b += (f'<circle cx="{x:.1f}" cy="{ly}" r="14" fill="{col}" fill-opacity=".14" stroke="{col}" stroke-opacity=".5"/>'
              f'<circle cx="{x:.1f}" cy="{ly}" r="5" fill="{col}"/>'
              + t(round(x, 1), 52, date, 13, col, 600, MONO, "middle")
              + t(round(x, 1), 136, label, 16, TEXT, 500, anchor="middle"))
    b += t(W - 36, h - 18, "plans change; the direction doesn't", 12, MUTED, 400, MONO, "end")
    write("roadmap", svg(W, h, b, CARDG + GRAD, "; ".join(f"{d}: {l}" for d, l, _ in MILESTONES)))


def footer():
    h = 120
    b = (t(W / 2, 58, FOOTER, 22, TEXT, 500, anchor="middle")
         + f'<rect x="{W/2-32}" y="76" width="64" height="3" rx="1.5" fill="url(#g)"/>'
         + t(W / 2, 108, "Lütfi Ülger · Merlger Co.", 13, MUTED, 400, MONO, "middle"))
    write("footer", svg(W, h, b, GRAD, FOOTER))


def snake_placeholder():
    # The real snake is drawn by the Platane/snk action; this only fills the slot until its first run.
    f = OUT / "generated" / "snake.svg"
    if f.exists():
        return
    h = 190
    b = panel(W, h) + t(W / 2, h / 2 + 5, "contribution snake appears after the first workflow run", 14, MUTED, 400, MONO, "middle")
    f.write_text(svg(W, h, b, CARDG, "Contribution snake"), encoding="utf-8")


def main():
    OUT.mkdir(exist_ok=True)
    (OUT / "generated").mkdir(exist_ok=True)
    banner()
    divider()
    about()
    principles()
    focus()
    for c in CARDS:
        card(*c)
    stack()
    roadmap()
    footer()
    snake_placeholder()
    for b in BUTTONS:
        button(*b)
    for s in SECTIONS:
        section(*s)
    print("assets written to", OUT)


if __name__ == "__main__":
    main()

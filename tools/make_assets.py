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
PINK = "#ff79c6"
CYAN = "#4fd6f7"
ORANGE = "#ff9f5a"
GREEN = "#6ee7a0"

SANS = "'Segoe UI Variable','Segoe UI',system-ui,-apple-system,'Helvetica Neue',Arial,sans-serif"
MONO = "'Cascadia Code',Consolas,'SF Mono','Courier New',monospace"
W = 1200

# ---------------------------------------------------------------- content
NAME = "Lütfi Ülger"
ROLE = "Founder @ Merlger Co. · AI automation · Social media · Cybersecurity"
CHIPS = [("AI engineering", VIOLET), ("Purple team", RED), ("Social media", PINK)]
STATUS = "Open for remote projects worldwide"

ABOUT = [
    "I'm Lütfi, founder of Merlger Co., a technology studio that helps companies anywhere",
    "in the world automate their work with AI, grow on social media and stay secure.",
    "I come from business and finance (former CEO), so every project starts with your",
    "goals and numbers, not with the tools. Remote, async, in English or Turkish.",
]

SERVICES = [
    ("AI knowledge assistants", "Chat with your company docs,", "answers with sources", VIOLET, "AI"),
    ("Workflow automation", "Reports, research and admin", "running on autopilot", CYAN, "⚙"),
    ("Security health check", "SMB audit with a clear,", "prioritised fix list", RED, "✓"),
    ("Cloud & e-mail hardening", "Microsoft 365, Google Workspace,", "SPF · DKIM · DMARC", ORANGE, "@"),
    ("Social media systems", "Brand identity, content engine", "and analytics", PINK, "#"),
    ("Account protection", "Business pages and ad accounts", "locked down against takeover", TEAL, "◈"),
]

PROCESS = [
    ("Discover", "Short call, written scope", CYAN),
    ("Build", "AI, automation, content", VIOLET),
    ("Secure", "Test, harden, verify", RED),
    ("Report", "Clear handover + docs", AMBER),
]

ENGAGE = [
    ("Remote · worldwide", GREEN), ("English & Turkish", CYAN), ("Async-friendly", VIOLET),
    ("NDA on request", PINK), ("Fixed price or monthly", AMBER),
]

# Internationally recognised certifications, as targets on the purple-team path.
# Move a name into EARNED once it is passed and it gets a check mark.
CERTS = [
    ("2027", "Foundation", [("CompTIA Security+", RED), ("INE eJPT", ORANGE)]),
    ("2028", "Professional", [("OffSec OSCP", ORANGE), ("SBT BTL1", BLUE)]),
    ("2029", "Advanced", [("CRTO", RED), ("OffSec OSDA", ORANGE), ("Microsoft AZ-500", CYAN)]),
    ("2030", "Expert", [("OffSec OSEP", ORANGE), ("SBT BTL2", BLUE)]),
    ("2031", "Elite", [("OffSec OSCE³", ORANGE), ("ISO 27001 LI", GREEN)]),
    ("2032", "Leadership", [("ISC2 CISSP", VIOLET)]),
]
EARNED = set()

CTA_TITLE = "Have a project in mind?"
CTA_TEXT = "Tell me what you want to automate, grow or protect."

PRINCIPLES = [
    ("Permission first", "No scan, no test, no probe without a written scope.", BLUE),
    ("AI as a coach", "Tools speed me up; they never learn in my place.", VIOLET),
    ("Honest plans", "Measure weekly, write the honest note, adjust.", TEAL),
]

FOCUS = [
    ("AI engineering", "52-week path: Python, LLM APIs, RAG, agents, evaluation", VIOLET),
    ("Purple team · tier 1", "Security+ and eJPT, home lab with Kali, AD and Wazuh", RED),
    ("Merlger Co.", "Delivering AI, social media and security projects", TEAL),
    ("Daily driver", "Claude Code + Obsidian second brain for plans and code", AMBER),
]

STACK = [
    ("Python", "#4b8bbe"), ("Claude Code", "#d97757"), ("LLM APIs", VIOLET), ("Git", "#f05033"),
    ("GitHub", "#c9d1d9"), ("Linux", AMBER), ("Kali Linux", "#557cf2"), ("Wazuh", "#3fb5d6"),
    ("Active Directory", BLUE), ("Node.js", "#68a063"), ("Obsidian", "#8b6cef"), ("Markdown", SOFT),
]

FOOTER = "Defend first. Automate the rest."

BUTTONS = [
    ("btn-github", "GitHub", "github"),
    ("btn-linkedin", "LinkedIn", "linkedin"),
    ("btn-mail", "E-mail", "mail"),
]

SECTIONS = [
    ("h-about", "01", "About", CYAN),
    ("h-services", "02", "Services", VIOLET),
    ("h-process", "03", "How we work", PINK),
    ("h-focus", "04", "Current focus", AMBER),
    ("h-roadmap", "05", "Certification path", RED),
    ("h-activity", "06", "Activity", TEAL),
    ("h-stack", "07", "Toolbox", ORANGE),
    ("h-connect", "08", "Let's work together", GREEN),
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


GRAD = (f'<linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{CYAN}"/>'
        f'<stop offset=".35" stop-color="{VIOLET}"/><stop offset=".7" stop-color="{PINK}"/>'
        f'<stop offset="1" stop-color="{ORANGE}"/></linearGradient>')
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
    blobs = [(160, 30, 200, CYAN, .22, (30, -18)), (560, 340, 200, VIOLET, .26, (-26, 16)),
             (1000, 60, 220, PINK, .22, (24, -14)), (1130, 310, 160, ORANGE, .20, (-18, -10))]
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
    sw = text_w(STATUS, 13, 600) + 52
    b += (f'<rect x="80" y="38" width="{sw:.1f}" height="30" rx="15" fill="{GREEN}" fill-opacity=".12" '
          f'stroke="{GREEN}" stroke-opacity=".5"/>'
          f'<circle cx="98" cy="53" r="4" fill="{GREEN}"/>'
          f'<circle cx="98" cy="53" r="4" fill="none" stroke="{GREEN}" stroke-width="2">'
          f'<animate attributeName="r" values="4;11" dur="1.8s" repeatCount="indefinite"/>'
          f'<animate attributeName="opacity" values=".9;0" dur="1.8s" repeatCount="indefinite"/></circle>'
          + t(112, 58, STATUS, 13, GREEN, 600))
    b += t(80, 106, "hello, I'm", 17, MUTED, font=MONO)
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
    for r, col, op in [(150, CYAN, .30), (112, VIOLET, .34), (76, PINK, .36)]:
        b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-opacity="{op}" stroke-width="1.2"/>'
    b += (f'<circle cx="{cx}" cy="{cy}" r="150" fill="none" stroke="url(#g)" stroke-width="2" '
          f'stroke-dasharray="60 880" stroke-linecap="round"><animateTransform attributeName="transform" '
          f'type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="18s" repeatCount="indefinite"/></circle>')
    for r, col, dur, start in [(150, ORANGE, 22, 0), (112, CYAN, 15, 120), (76, GREEN, 10, 240)]:
        b += (f'<circle cx="{cx + r}" cy="{cy}" r="5" fill="{col}"><animateTransform attributeName="transform" '
              f'type="rotate" from="{start} {cx} {cy}" to="{start + 360} {cx} {cy}" dur="{dur}s" '
              f'repeatCount="indefinite"/></circle>')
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


def section(name, num, title, col):
    h = 84
    b = (f'<rect x="0" y="32" width="28" height="28" rx="8" fill="{col}" fill-opacity=".14" stroke="{col}" stroke-opacity=".5"/>'
         + t(14, 51, num, 12, col, 700, MONO, "middle")
         + t(44, 56, title, 28, TEXT, 600, extra='letter-spacing="-.3"')
         + f'<rect x="44" y="68" width="44" height="3" rx="1.5" fill="{col}"/>'
         + f'<line x1="{66 + text_w(title, 28, 600):.0f}" y1="46" x2="{W}" y2="46" stroke="url(#fade{num})"/>')
    defs = (f'<linearGradient id="fade{num}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{col}" '
            f'stop-opacity=".6"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></linearGradient>')
    write(name, svg(W, h, b, defs, title))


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


def services():
    cols, gap, ch = 3, 20, 168
    cw = (W - (cols - 1) * gap) / cols
    rows = (len(SERVICES) + cols - 1) // cols
    h = rows * ch + (rows - 1) * gap
    b = ""
    for i, (title, l1, l2, col, glyph) in enumerate(SERVICES):
        x, y = (i % cols) * (cw + gap), (i // cols) * (ch + gap)
        b += (f'<g transform="translate({x:.1f} {y})">'
              f'<rect width="{cw:.1f}" height="{ch}" rx="18" fill="url(#card)"/>'
              f'<rect width="{cw:.1f}" height="{ch}" rx="18" fill="url(#tint{i})"/>'
              f'<rect x=".5" y=".5" width="{cw-1:.1f}" height="{ch-1}" rx="17.5" fill="none" stroke="{col}" stroke-opacity=".35"/>'
              f'<rect x="26" y="26" width="44" height="44" rx="12" fill="{col}" fill-opacity=".16" stroke="{col}" stroke-opacity=".6"/>'
              + t(48, 55, glyph, 18, col, 700, anchor="middle")
              + t(26, 104, title, 19, TEXT, 600)
              + t(26, 130, l1, 14, SOFT)
              + t(26, 150, l2, 14, SOFT)
              + f'<circle cx="{cw-28:.1f}" cy="48" r="3" fill="{col}"/></g>')
    defs = CARDG + "".join(
        f'<linearGradient id="tint{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c[3]}" '
        f'stop-opacity=".16"/><stop offset=".6" stop-color="{c[3]}" stop-opacity="0"/></linearGradient>'
        for i, c in enumerate(SERVICES))
    write("services", svg(W, h, b, defs, "Services: " + ", ".join(c[0] for c in SERVICES)))


def process():
    h = 170
    b = panel(W, h)
    n = len(PROCESS)
    seg = (W - 80) / n
    for i, (title, desc, col) in enumerate(PROCESS):
        cx = 40 + seg * i + seg / 2
        if i < n - 1:
            x1, x2 = cx + 40, cx + seg - 40
            b += (f'<line x1="{x1:.1f}" y1="62" x2="{x2:.1f}" y2="62" stroke="{col}" stroke-width="2" '
                  f'stroke-dasharray="4 8" stroke-opacity=".8"><animate attributeName="stroke-dashoffset" '
                  f'from="24" to="0" dur="1.2s" repeatCount="indefinite"/></line>'
                  f'<path d="M{x2-6:.1f} 56 l7 6 l-7 6" fill="none" stroke="{col}" stroke-width="2" '
                  f'stroke-linecap="round" stroke-linejoin="round"/>')
        b += (f'<circle cx="{cx:.1f}" cy="62" r="28" fill="{col}" fill-opacity=".14" stroke="{col}" stroke-opacity=".7"/>'
              + t(round(cx, 1), 69, f"0{i+1}", 18, col, 700, MONO, "middle")
              + t(round(cx, 1), 118, title, 19, TEXT, 600, anchor="middle")
              + t(round(cx, 1), 143, desc, 14, SOFT, anchor="middle"))
    write("process", svg(W, h, b, CARDG, "How we work: " + ", ".join(f"{a} ({d})" for a, d, _ in PROCESS)))


def engage():
    h, ph, gap, size = 52, 38, 12, 14
    widths = [text_w(lbl, size, 500) + 46 for lbl, _ in ENGAGE]
    x = (W - (sum(widths) + gap * (len(ENGAGE) - 1))) / 2
    b = ""
    for (lbl, col), w in zip(ENGAGE, widths):
        p, _ = pill(round(x, 1), 7, lbl, col, size, ph)
        b += p
        x += w + gap
    write("engage", svg(W, h, b, "", " · ".join(lbl for lbl, _ in ENGAGE)))


def certs():
    n = len(CERTS)
    h = 360
    b = panel(W, h)
    b += t(40, 46, "Internationally recognised certifications on my purple-team path", 16, TEXT, 600)
    b += t(W - 40, 46, "target year", 12, MUTED, 400, MONO, "end")
    x0, x1, ly = 120, W - 120, 118
    b += f'<line x1="{x0}" y1="{ly}" x2="{x1}" y2="{ly}" stroke="{LINE}" stroke-width="3"/>'
    b += (f'<line x1="{x0}" y1="{ly}" x2="{x1}" y2="{ly}" stroke="url(#g)" stroke-width="3" stroke-dasharray="8 10">'
          f'<animate attributeName="stroke-dashoffset" from="36" to="0" dur="1.6s" repeatCount="indefinite"/></line>')
    tier_cols = [RED, ORANGE, AMBER, PINK, VIOLET, CYAN]
    for i, (year, tier, items) in enumerate(CERTS):
        x = x0 + i * (x1 - x0) / (n - 1)
        col = tier_cols[i % len(tier_cols)]
        b += (t(round(x, 1), 84, year, 15, col, 700, MONO, "middle")
              + f'<circle cx="{x:.1f}" cy="{ly}" r="16" fill="{col}" fill-opacity=".16" stroke="{col}" stroke-opacity=".7"/>'
              + f'<circle cx="{x:.1f}" cy="{ly}" r="6" fill="{col}"/>'
              + t(round(x, 1), 160, f"TIER {i+1} · {tier.upper()}", 11, MUTED, 600, MONO, "middle",
                  'letter-spacing="1"'))
        for k, (name, ccol) in enumerate(items):
            bw = max(text_w(name, 13, 600) + 30, 120)
            by = 178 + k * 44
            done = name in EARNED
            b += (f'<rect x="{x-bw/2:.1f}" y="{by}" width="{bw:.1f}" height="34" rx="10" fill="{ccol}" '
                  f'fill-opacity="{.30 if done else .12}" stroke="{ccol}" stroke-opacity=".6"/>'
                  + t(round(x, 1), by + 22, ("✓ " if done else "") + name, 13, TEXT, 600, anchor="middle"))
    b += t(40, h - 22, "✓ marks a certification already earned", 12, MUTED, 400, MONO)
    b += t(W - 40, h - 22, "CompTIA · INE · OffSec · Security Blue Team · Microsoft · ISO · ISC2", 12, MUTED, 400, MONO, "end")
    write("roadmap", svg(W, h, b, CARDG + GRAD,
                         "Certification path: " + "; ".join(f"{y} {', '.join(c for c, _ in it)}" for y, _, it in CERTS)))


def cta():
    h = 190
    b = (f'<rect width="{W}" height="{h}" rx="22" fill="url(#card)"/>'
         f'<rect width="{W}" height="{h}" rx="22" fill="url(#ctag)" opacity=".22"/>'
         f'<rect x="1" y="1" width="{W-2}" height="{h-2}" rx="21" fill="none" stroke="url(#g)" stroke-width="2"/>'
         + t(W / 2, 80, CTA_TITLE, 34, TEXT, 600, anchor="middle", extra='letter-spacing="-.5"')
         + t(W / 2, 118, CTA_TEXT, 18, SOFT, anchor="middle")
         + f'<rect x="{W/2-40}" y="140" width="80" height="3" rx="1.5" fill="url(#g)"/>')
    defs = CARDG + GRAD + (
        f'<linearGradient id="ctag" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{CYAN}"/>'
        f'<stop offset=".5" stop-color="{VIOLET}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>')
    write("cta", svg(W, h, b, defs, f"{CTA_TITLE} {CTA_TEXT}"))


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
    services()
    process()
    engage()
    stack()
    certs()
    cta()
    footer()
    snake_placeholder()
    for b in BUTTONS:
        button(*b)
    for s in SECTIONS:
        section(*s)
    print("assets written to", OUT)


if __name__ == "__main__":
    main()

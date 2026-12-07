#!/usr/bin/env python3
"""Generate the profile SVG assets (dark and light variants) into ../assets."""

from pathlib import Path

from simple_icons import SIMPLE_ICONS

OUT = Path(__file__).resolve().parent.parent / "assets"

THEMES = {
    "dark": {
        "bg": "#080E19", "panel": "#0E1928", "cyan": "#59D8ED", "emerald": "#36E4AD",
        "text": "#EDF6FF", "muted": "#A4B5C9", "border": "#253E53", "grid": "#253E53",
        "grid_opacity": "0.35", "glow_opacity": "0.20", "trace_opacity": "0.6",
    },
    "light": {
        "bg": "#F4F8FB", "panel": "#FFFFFF", "cyan": "#0A7C91", "emerald": "#08805A",
        "text": "#0A1424", "muted": "#475A70", "border": "#C7D6E2", "grid": "#D5E1EA",
        "grid_opacity": "0.7", "glow_opacity": "0.10", "trace_opacity": "0.7",
    },
}

SANS = "'Segoe UI', Inter, 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"

# The only motion on the page: hero circuit traces draw in once on load.
MOTION = """
    .trace { stroke-dasharray: 1000; animation: draw 1.6s cubic-bezier(.2, .7, .2, 1) both; }
    .late { animation-delay: .35s; }
    @keyframes draw { from { stroke-dashoffset: 1000; } to { stroke-dashoffset: 0; } }
    @media (prefers-reduced-motion: reduce) { .trace { animation: none; } }
"""


def frame(t, w, h, grid=False):
    pattern = f"""
    <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M40 0H0V40" fill="none" stroke="{t['grid']}" stroke-width="1"/>
    </pattern>""" if grid else ""
    fill = f'\n    <rect width="{w}" height="{h}" fill="url(#grid)" opacity="{t["grid_opacity"]}"/>' if grid else ""
    return f"""  <defs>{pattern}
    <clipPath id="frame"><rect width="{w}" height="{h}" rx="20"/></clipPath>
  </defs>
  <rect width="{w}" height="{h}" rx="20" fill="{t['bg']}"/>
  <g clip-path="url(#frame)">{fill}"""


def frame_end(t, w, h):
    return f"""  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="19.5" fill="none" stroke="{t['border']}"/>"""


def chip(t, cx, cy, half, pins, pin_len, pin_w, rx):
    """IC package with pins on all four sides."""
    step = 2 * half / (pins + 1)
    offs = [-half + step * (i + 1) for i in range(pins)]
    rects = []
    for o in offs:
        rects += [
            (cx + o - pin_w / 2, cy - half - pin_len, pin_w, pin_len),
            (cx + o - pin_w / 2, cy + half, pin_w, pin_len),
            (cx - half - pin_len, cy + o - pin_w / 2, pin_len, pin_w),
            (cx + half, cy + o - pin_w / 2, pin_len, pin_w),
        ]
    pin_svg = "".join(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}"/>' for x, y, w, h in rects)
    return f"""    <g fill="{t['muted']}" opacity="0.8">{pin_svg}</g>
    <rect x="{cx - half}" y="{cy - half}" width="{2 * half}" height="{2 * half}" rx="{rx}" fill="{t['panel']}" stroke="{t['cyan']}" stroke-width="2"/>"""


def pills(t, x, y, labels, color="emerald", fs=15, h=34, gap=10):
    """Row of rounded mono labels starting at (x, y)."""
    out = []
    for label in labels:
        w = 30 + round(len(label) * fs * 0.6)
        out.append(f'    <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h / 2:g}" fill="{t["bg"]}" stroke="{t["border"]}"/>'
                   f'<text x="{x + w / 2:g}" y="{y + h / 2 + fs * 0.35:g}" font-family="{MONO}" font-size="{fs}" '
                   f'fill="{t[color]}" text-anchor="middle">{label.replace("&", "&amp;")}</text>')
        x += w + gap
    return "\n".join(out)


def hero(t):
    w, h, cx, cy, half = 1200, 400, 970, 200, 84
    traces = [
        ("M937 102V64L917 44V0", ""), ("M1003 102V74L1033 44H1200", "late"), ("M959 102V40", ""),
        ("M1068 167H1110L1140 137V96", "late"), ("M1068 211H1200", ""), ("M1068 255H1100L1130 285V330", "late"),
        ("M959 298V340L939 360V400", ""), ("M1003 298V336L1023 356H1200", "late"),
        ("M872 167H820L790 137H748", ""), ("M872 233H830L800 263V316", "late"),
    ]
    pads = [(959, 36), (1140, 92), (1130, 334), (744, 137), (800, 320)]
    trace_svg = "\n".join(f'      <path class="trace {c}" d="{d}"/>' for d, c in traces)
    pad_svg = "".join(f'<circle cx="{x}" cy="{y}" r="4.5"/>' for x, y in pads)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">
  <title id="t">Akın BİÇER, IT Coordinator, DevOps and Software Developer. Ankara, Türkiye. In IT since 2018.</title>
  <desc id="d">Building software. Securing systems. Engineering better solutions.</desc>
  <style>{MOTION}</style>
  <defs>
    <radialGradient id="glow" cx="{cx / w:.3f}" cy="{cy / h:.3f}" r="0.4">
      <stop offset="0" stop-color="{t['cyan']}" stop-opacity="{t['glow_opacity']}"/>
      <stop offset="1" stop-color="{t['cyan']}" stop-opacity="0"/>
    </radialGradient>
  </defs>
{frame(t, w, h, grid=True)}
    <rect width="{w}" height="{h}" fill="url(#glow)"/>
    <g fill="none" stroke="{t['cyan']}" stroke-opacity="{t['trace_opacity']}" stroke-width="2" stroke-linejoin="round">
{trace_svg}
    </g>
    <g fill="{t['bg']}" stroke="{t['cyan']}" stroke-width="2">{pad_svg}</g>
{chip(t, cx, cy, half, 6, 14, 6, 12)}
    <rect x="{cx - half + 22}" y="{cy - half + 22}" width="{2 * half - 44}" height="{2 * half - 44}" rx="6" fill="none" stroke="{t['border']}" stroke-width="1.5"/>
    <circle cx="{cx - half + 13}" cy="{cy - half + 13}" r="3.5" fill="{t['emerald']}"/>
    <text x="{cx}" y="{cy + 22}" font-family="{MONO}" font-size="62" font-weight="700" fill="{t['cyan']}" text-anchor="middle">AB</text>
    <text x="64" y="76" font-family="{MONO}" font-size="18"><tspan fill="{t['emerald']}">~/cynegeirus</tspan><tspan fill="{t['muted']}"> $ whoami</tspan></text>
    <text x="60" y="152" font-family="{SANS}" font-size="74" font-weight="800" fill="{t['text']}">Akın BİÇER</text>
    <text x="64" y="200" font-family="{SANS}" font-size="28" font-weight="600" fill="{t['cyan']}">IT Coordinator · DevOps · Software Developer</text>
    <g font-family="{SANS}" font-size="23" fill="{t['muted']}">
      <text x="64" y="252">Building software. Securing systems.</text>
      <text x="64" y="284">Engineering better solutions.</text>
    </g>
{pills(t, 64, 318, ["Ankara, Türkiye", "In IT since 2018", "Infra + Code + Security"])}
{frame_end(t, w, h)}
</svg>
"""


ICONS = {
    "code": '<path d="M16 14 6 24l10 10M32 14l10 10-10 10M27 9l-6 30"/>',
    "shield": '<path d="M24 5 40 11v12c0 10-7 17-16 20C15 40 8 33 8 23V11z"/><path d="m17 24 5 5 9-10"/>',
    "server": '<rect x="7" y="7" width="34" height="14" rx="3"/><rect x="7" y="27" width="34" height="14" rx="3"/>'
              '<path d="M14 14h.01M14 34h.01M22 14h12M22 34h12"/>',
    "loop": '<path d="M14 17c-9 0-9 14 0 14 7 0 13-14 20-14 9 0 9 14 0 14-7 0-13-14-20-14z"/>',
}

FOCUS = [
    ("01", "Software Engineering", "code",
     ("Web, desktop and API software for", "Windows and Linux, built to last."),
     [".NET", "Python", "TypeScript", "React"]),
    ("02", "Cybersecurity", "shield",
     ("Firewalls, identity and PKI, with", "security designed in from day one."),
     ["FreeIPA", "PKI", "Firewalls", "Pentesting"]),
    ("03", "IT Infrastructure", "server",
     ("Servers, networks, databases and", "the company-wide IT backbone."),
     ["Linux", "Windows", "PostgreSQL", "VoIP"]),
    ("04", "DevOps & Automation", "loop",
     ("Containerized stacks, CI/CD and", "repeatable, monitored delivery."),
     ["Docker", "Kubernetes", "Actions", "Zabbix"]),
]


def focus(t):
    w, h, pad, gap = 1200, 680, 32, 24
    cw, ch = (w - 2 * pad - gap) // 2, (h - 2 * pad - gap) // 2
    cards = []
    for i, (num, title, icon, desc, tags) in enumerate(FOCUS):
        x, y = pad + (i % 2) * (cw + gap), pad + (i // 2) * (ch + gap)
        cards.append(f"""    <g transform="translate({x} {y})">
      <rect width="{cw}" height="{ch}" rx="16" fill="{t['panel']}" stroke="{t['border']}"/>
      <text x="36" y="60" font-family="{MONO}" font-size="18" fill="{t['cyan']}">{num}</text>
      <g transform="translate({cw - 92} 28)">
        <rect width="64" height="64" rx="14" fill="{t['bg']}" stroke="{t['border']}"/>
        <g transform="translate(8 8)" fill="none" stroke="{t['cyan']}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">{ICONS[icon]}</g>
      </g>
      <text x="36" y="128" font-family="{SANS}" font-size="33" font-weight="700" fill="{t['text']}">{title.replace('&', '&amp;')}</text>
      <g font-family="{SANS}" font-size="23" fill="{t['muted']}">
        <text x="36" y="178">{desc[0]}</text>
        <text x="36" y="212">{desc[1]}</text>
      </g>
{pills(t, 36, 244, tags, color="cyan", fs=14, h=32)}
    </g>""")
    names = "; ".join(f"{f[1]}: {' '.join(f[3])} ({', '.join(f[4])})" for f in FOCUS).replace("&", "and")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t">
  <title id="t">Engineering focus: {names}</title>
{frame(t, w, h)}
{chr(10).join(cards)}
{frame_end(t, w, h)}
</svg>
"""


STEPS = [("RESEARCH", "understand"), ("DESIGN", "architect"), ("BUILD", "implement"),
         ("SECURE", "harden"), ("IMPROVE", "iterate")]


def philosophy(t):
    w, h, r, cy = 1200, 240, 34, 100
    xs = [120 + i * 240 for i in range(len(STEPS))]
    links = "\n".join(
        f'    <line x1="{a + r + 12}" y1="{cy}" x2="{b - r - 14}" y2="{cy}" stroke="{t["border"]}" stroke-width="2"/>\n'
        f'    <path d="M{b - r - 22} {cy - 7} l8 7 -8 7" fill="none" stroke="{t["cyan"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
        for a, b in zip(xs, xs[1:]))
    nodes = "\n".join(f"""    <g>
      <circle cx="{x}" cy="{cy}" r="{r}" fill="{t['panel']}" stroke="{t['cyan']}" stroke-width="2"/>
      <text x="{x}" y="{cy + 6}" font-family="{MONO}" font-size="18" font-weight="700" fill="{t['cyan']}" text-anchor="middle">{i + 1:02d}</text>
      <text x="{x}" y="{cy + 74}" font-family="{SANS}" font-size="24" font-weight="800" letter-spacing="1.5" fill="{t['text']}" text-anchor="middle">{name}</text>
      <text x="{x}" y="{cy + 104}" font-family="{SANS}" font-size="19" fill="{t['muted']}" text-anchor="middle">{sub}</text>
    </g>""" for i, (x, (name, sub)) in enumerate(zip(xs, STEPS)))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t">
  <title id="t">Engineering philosophy: Research, Design, Build, Secure, Improve</title>
{frame(t, w, h)}
{links}
{nodes}
{frame_end(t, w, h)}
</svg>
"""


def footer(t):
    w, h = 1200, 150
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t">
  <title id="t">Build with purpose. Secure by design. Improve continuously.</title>
{frame(t, w, h)}
{chip(t, 600, 50, 20, 3, 6, 3, 4)}
    <text x="600" y="55" font-family="{MONO}" font-size="14" font-weight="700" fill="{t['cyan']}" text-anchor="middle">AB</text>
    <text x="600" y="114" font-family="{SANS}" font-size="27" font-weight="600" fill="{t['text']}" text-anchor="middle">Build with purpose. Secure by design. Improve continuously.</text>
{frame_end(t, w, h)}
</svg>
"""


CURSOR = """
    .cursor { animation: blink 1.1s steps(1) infinite; }
    @keyframes blink { 50% { opacity: 0; } }
    @media (prefers-reduced-motion: reduce) { .cursor { animation: none; } }
"""

# (highlighted part, rest of the line)
NOW = [
    ("IT Coordinator at SESASIS", ": team, infrastructure, servers, firewalls"),
    ("Senior Software Developer at Ajans graphia", ": web and desktop apps"),
    ("Vice President at Genç İş Adamları Platformu", ""),
    ("Bringing DevOps to in-house software", ": CI/CD, containers, monitoring"),
    ("Exploring", ": Kubernetes and computer vision with YOLO"),
]


def now(t):
    w, top, step = 1200, 150, 40
    last = top + (len(NOW) - 1) * step
    h = last + 92
    rows = "\n".join(
        f'    <text x="64" y="{top + i * step}" font-family="{MONO}" font-size="18"><tspan fill="{t["emerald"]}">→</tspan>'
        f'<tspan x="94" fill="{t["text"]}" font-weight="700">{a}</tspan><tspan fill="{t["muted"]}">{b}</tspan></text>'
        for i, (a, b) in enumerate(NOW))
    dots = "".join(f'<circle cx="{36 + i * 20}" cy="30" r="6" fill="{c}"/>'
                   for i, c in enumerate((t["border"], t["border"], t["emerald"])))
    title = "Now: " + "; ".join(a + b for a, b in NOW) + "."
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t">
  <title id="t">{title}</title>
  <style>{CURSOR}</style>
{frame(t, w, h)}
    <rect width="{w}" height="60" fill="{t['panel']}"/><path d="M0 60.5H{w}" stroke="{t['border']}"/>
    {dots}
    <text x="{w / 2:g}" y="36" font-family="{MONO}" font-size="15" fill="{t['muted']}" text-anchor="middle">now.md, updated 2026-12</text>
    <text x="40" y="108" font-family="{MONO}" font-size="18"><tspan fill="{t['emerald']}">~/cynegeirus</tspan><tspan fill="{t['muted']}"> $ cat now.md</tspan></text>
{rows}
    <text x="40" y="{last + 52}" font-family="{MONO}" font-size="18"><tspan fill="{t['emerald']}">~/cynegeirus</tspan><tspan fill="{t['muted']}"> $ </tspan></text>
    <rect class="cursor" x="202" y="{last + 37}" width="10" height="20" fill="{t['cyan']}"/>
{frame_end(t, w, h)}
</svg>
"""


# (year, role lines, organization lines, ongoing)
JOURNEY = [
    ("2018", ["Student Intern"], ["MİA Teknoloji"], False),
    ("2019", ["Technical Support", "Specialist"], ["MAPEG"], False),
    ("2020", ["Informatics", "Personnel"], ["TURKSTAT"], False),
    ("2022", ["Senior Software", "Developer"], ["Ajans graphia"], True),
    ("2023", ["Vice President"], ["Genç İş Adamları", "Platformu"], True),
    ("2024", ["IT Coordinator"], ["SESASIS"], True),
]


def journey(t):
    w, h, ly, x0, dx = 1200, 330, 150, 130, 188
    xs = [x0 + i * dx for i in range(len(JOURNEY))]
    nodes = []
    for x, (year, role, org, live) in zip(xs, JOURNEY):
        fill = t["emerald"] if live else t["bg"]
        stroke = t["emerald"] if live else t["cyan"]
        nodes.append(f'    <text x="{x}" y="{ly - 26}" font-family="{MONO}" font-size="19" font-weight="700" fill="{t["cyan"]}" text-anchor="middle">{year}</text>')
        nodes.append(f'    <circle cx="{x}" cy="{ly}" r="9" fill="{fill}" stroke="{stroke}" stroke-width="2.5"/>')
        y = ly + 46
        for line in role:
            nodes.append(f'    <text x="{x}" y="{y}" font-family="{SANS}" font-size="17" font-weight="700" fill="{t["text"]}" text-anchor="middle">{line}</text>')
            y += 22
        y += 6
        for line in org:
            nodes.append(f'    <text x="{x}" y="{y}" font-family="{SANS}" font-size="15" fill="{t["muted"]}" text-anchor="middle">{line}</text>')
            y += 20
    title = "Career journey: " + "; ".join(
        f"{y} {' '.join(r)} at {' '.join(o)}{' (ongoing)' if live else ''}" for y, r, o, live in JOURNEY) + "."
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t">
  <title id="t">{title}</title>
  <style>{MOTION}</style>
{frame(t, w, h, grid=True)}
    <text x="40" y="52" font-family="{MONO}" font-size="18"><tspan fill="{t['emerald']}">~/cynegeirus</tspan><tspan fill="{t['muted']}"> $ git log --career</tspan></text>
    <circle cx="{w - 150}" cy="46" r="6" fill="{t['emerald']}"/><text x="{w - 136}" y="51.5" font-family="{MONO}" font-size="15" fill="{t['muted']}">ongoing</text>
    <path class="trace" d="M40 {ly}H{w - 40}" fill="none" stroke="{t['cyan']}" stroke-opacity="{t['trace_opacity']}" stroke-width="2"/>
{chr(10).join(nodes)}
{frame_end(t, w, h)}
</svg>
"""


def contrast(a, b):
    """WCAG contrast ratio between two #RRGGBB colors."""
    def lum(c):
        ch = [int(c.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4)]
        r, g, b = (x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in ch)
        return 0.2126 * r + 0.7152 * g + 0.0722 * b
    hi, lo = sorted((lum(a), lum(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


# (label, Simple Icons slug or monogram when the brand has no icon there)
STACK = [
    ("LANGUAGES", [("C#", "C#"), ("Java", "openjdk"), ("Python", "python"), ("TypeScript", "typescript"),
                   ("JavaScript", "javascript"), ("Bash", "gnubash"), ("PowerShell", "PS"), ("SQL", "SQL")]),
    ("BACKEND", [(".NET", "dotnet"), ("Spring Boot", "springboot"), ("FastAPI", "fastapi"),
                 ("SQLAlchemy", "sqlalchemy"), ("GraphQL", "graphql"), ("Payload CMS", "payloadcms"),
                 ("EF Core", "EF"), ("Swagger", "swagger")]),
    ("DATA", [("PostgreSQL", "postgresql"), ("Redis", "redis"), ("MariaDB", "mariadb"), ("Oracle", "ORA"),
              ("Cassandra", "apachecassandra"), ("Kafka", "apachekafka"), ("SeaweedFS", "SW"), ("SciPy", "scipy")]),
    ("INFRASTRUCTURE", [("Ubuntu", "ubuntu"), ("Debian", "debian"), ("Rocky Linux", "rockylinux"),
                        ("Linux", "linux"), ("Windows", "WIN"), ("NGINX", "nginx"), ("Zabbix", "Z"),
                        ("OpenTelemetry", "opentelemetry")]),
    ("FRONTEND", [("React", "react"), ("Next.js", "nextdotjs"), ("HTML", "html5"), ("CSS", "css")]),
    ("DEVOPS", [("Docker", "docker"), ("Kubernetes", "kubernetes"), ("GitHub Actions", "githubactions"),
                ("Dependabot", "dependabot")]),
    ("AI & VISION", [("OpenCV", "opencv"), ("YOLO", "YOLO"), ("Hugging Face", "huggingface"), ("NumPy", "numpy")]),
    ("TOOLING", [("Git", "git"), ("Playwright", "PW"), ("Selenium", "selenium"), ("Prettier", "prettier")]),
]
SECURITY = ["FreeIPA", "Active Directory", "PKI & internal SSL", "Code signing", "firewalld", "gitleaks",
            "Squid proxy", "VPN"]


def glyph(t, slug, x, y, size):
    """Brand icon (or monogram) of the given size with its top-left corner at (x, y)."""
    if slug in SIMPLE_ICONS:
        color, d = SIMPLE_ICONS[slug]
        fill = f"#{color}" if contrast(f"#{color}", t["bg"]) >= 3 else t["text"]
        return f'<path transform="translate({x:g} {y:g}) scale({size / 24:g})" fill="{fill}" d="{d}"/>'
    fs = {1: 15, 2: 13, 3: 10.5}.get(len(slug), 9)
    return (f'<rect x="{x + 1:g}" y="{y + 1:g}" width="{size - 2:g}" height="{size - 2:g}" rx="7" fill="none" '
            f'stroke="{t["cyan"]}" stroke-width="1.8"/><text x="{x + size / 2:g}" y="{y + size / 2 + fs * 0.36:g}" '
            f'font-family="{MONO}" font-size="{fs}" font-weight="700" fill="{t["cyan"]}" text-anchor="middle">{slug}</text>')


def stack(t):
    w, pad, gap, cols = 1200, 20, 20, 4
    card_w = (w - 2 * pad - gap) // 2
    tile_w, tile_h, tile_gap, inset, head = (card_w - 32 - 3 * 10) // cols, 88, 10, 16, 54
    body, y, n = [], pad, 0
    for i in range(0, len(STACK), 2):
        pair = STACK[i:i + 2]
        rows = max(-(-len(items) // cols) for _, items in pair)
        card_h = head + rows * tile_h + (rows - 1) * tile_gap + inset
        for j, (name, items) in enumerate(pair):
            n += 1
            x = pad + j * (card_w + gap)
            body.append(f'    <rect x="{x}" y="{y}" width="{card_w}" height="{card_h}" rx="16" fill="{t["panel"]}" stroke="{t["border"]}"/>')
            body.append(f'    <circle cx="{x + 24}" cy="{y + 27}" r="4" fill="none" stroke="{t["emerald"]}" stroke-width="2"/>'
                        f'<path d="M{x + 28} {y + 27}h14" stroke="{t["emerald"]}" stroke-width="2"/>')
            body.append(f'    <text x="{x + 50}" y="{y + 32.5}" font-family="{MONO}" font-size="16" font-weight="700" '
                        f'fill="{t["cyan"]}" letter-spacing="1.5">{n:02d}<tspan fill="{t["text"]}" dx="10">{name.replace("&", "&amp;")}</tspan></text>')
            for k, (label, slug) in enumerate(items):
                tx = x + inset + (k % cols) * (tile_w + tile_gap)
                ty = y + head + (k // cols) * (tile_h + tile_gap)
                body.append(f'    <rect x="{tx}" y="{ty}" width="{tile_w}" height="{tile_h}" rx="12" fill="{t["bg"]}" stroke="{t["border"]}"/>')
                body.append(f'    {glyph(t, slug, tx + tile_w / 2 - 15, ty + 14, 30)}')
                body.append(f'    <text x="{tx + tile_w / 2:g}" y="{ty + 70}" font-family="{SANS}" font-size="15" '
                            f'font-weight="600" fill="{t["text"]}" text-anchor="middle">{label}</text>')
        y += card_h + gap
    # Security card: text chips, wrapped to the card width.
    n += 1
    cw = w - 2 * pad
    chips, cx, cy = [], pad + inset, 0
    for label in SECURITY:
        chip_w = 28 + round(len(label) * 8.6)
        if cx + chip_w > pad + cw - inset:
            cx, cy = pad + inset, cy + 46
        chips.append((cx, cy, chip_w, label))
        cx += chip_w + 10
    card_h = head + cy + 36 + inset
    body.append(f'    <rect x="{pad}" y="{y}" width="{cw}" height="{card_h}" rx="16" fill="{t["panel"]}" stroke="{t["border"]}"/>')
    body.append(f'    <circle cx="{pad + 24}" cy="{y + 27}" r="4" fill="none" stroke="{t["emerald"]}" stroke-width="2"/>'
                f'<path d="M{pad + 28} {y + 27}h14" stroke="{t["emerald"]}" stroke-width="2"/>')
    body.append(f'    <text x="{pad + 50}" y="{y + 32.5}" font-family="{MONO}" font-size="16" font-weight="700" '
                f'fill="{t["cyan"]}" letter-spacing="1.5">{n:02d}<tspan fill="{t["text"]}" dx="10">SECURITY &amp; NETWORK</tspan></text>')
    for cx, cy, chip_w, label in chips:
        body.append(f'    <rect x="{cx}" y="{y + head + cy}" width="{chip_w}" height="36" rx="18" fill="{t["bg"]}" stroke="{t["border"]}"/>'
                    f'<text x="{cx + chip_w / 2:g}" y="{y + head + cy + 23.5}" font-family="{MONO}" font-size="14" '
                    f'fill="{t["emerald"]}" text-anchor="middle">{label.replace("&", "&amp;")}</text>')
    h = y + card_h + pad
    names = "; ".join(f"{g.title()}: " + ", ".join(lbl for lbl, _ in items) for g, items in STACK)
    title = f"Tech stack. {names}; Security and network: {', '.join(SECURITY)}.".replace("&", "and")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t">
  <title id="t">{title}</title>
{frame(t, w, h)}
{chr(10).join(body)}
{frame_end(t, w, h)}
</svg>
"""


# Contact dock: icon-only segments that join into one bar. Glyphs are 24x24.
CONNECT = {
    "github": ("GitHub", "fill", f'<path d="{SIMPLE_ICONS["github"][1]}"/>'),
    "linkedin": ("LinkedIn", "fill",
                 '<path fill-rule="evenodd" d="M4 1h16a3 3 0 0 1 3 3v16a3 3 0 0 1-3 3H4a3 3 0 0 1-3-3V4a3 3 0 0 1 3-3z'
                 'M5.5 9.5v9h3v-9zM7 4.6a1.7 1.7 0 1 0 0 3.4 1.7 1.7 0 0 0 0-3.4zM10.5 9.5v9h3v-4.6c0-1.2.5-2 1.5-2'
                 's1.4.8 1.4 2v4.6h3v-5.2c0-2.7-1.3-4-3.3-4-1.3 0-2.1.6-2.6 1.3V9.5z"/>'),
    "stackoverflow": ("Stack Overflow", "fill", f'<path d="{SIMPLE_ICONS["stackoverflow"][1]}"/>'),
    "x": ("X", "fill", f'<path d="{SIMPLE_ICONS["x"][1]}"/>'),
    "instagram": ("Instagram", "fill", f'<path d="{SIMPLE_ICONS["instagram"][1]}"/>'),
    "email": ("Email", "stroke", '<rect x="2" y="4.5" width="20" height="15" rx="2.5"/><path d="m3 6 9 7 9-7"/>'),
}


def connect(t, label, kind, glyph, pos):
    """One dock segment; pos is "first", "mid" or "last" so neighbours share a single border."""
    w, h, r = 60, 60, 16
    x0, x1 = (0.75 if pos == "first" else -r), (w - 0.75 if pos == "last" else w + r)
    sep = "" if pos == "last" else f'\n  <path d="M{w - 0.5} 0V{h}" stroke="{t["border"]}" stroke-width="1"/>'
    paint = (f'fill="{t["cyan"]}"' if kind == "fill" else
             f'fill="none" stroke="{t["cyan"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t">
  <title id="t">{label}</title>
  <rect x="{x0:g}" y="0.75" width="{x1 - x0:g}" height="{h - 1.5:g}" rx="{r}" fill="{t['panel']}" stroke="{t['border']}" stroke-width="1.5"/>{sep}
  <g transform="translate({(w - 24) / 2:g} {(h - 24) / 2:g})" {paint}>{glyph}</g>
</svg>
"""


def main():
    OUT.mkdir(exist_ok=True)
    (OUT / "connect").mkdir(exist_ok=True)
    for name, theme in THEMES.items():
        for part, build in (("hero", hero), ("now", now), ("focus", focus), ("journey", journey),
                            ("stack", stack), ("philosophy", philosophy)):
            (OUT / f"{part}-{name}.svg").write_text(build(theme), encoding="utf-8")
        keys = list(CONNECT)
        for i, (key, (label, kind, glyph)) in enumerate(CONNECT.items()):
            pos = "first" if i == 0 else "last" if i == len(keys) - 1 else "mid"
            (OUT / "connect" / f"{key}-{name}.svg").write_text(connect(theme, label, kind, glyph, pos), encoding="utf-8")
    (OUT / "footer.svg").write_text(footer(THEMES["dark"]), encoding="utf-8")


if __name__ == "__main__":
    main()

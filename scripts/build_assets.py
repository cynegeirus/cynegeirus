#!/usr/bin/env python3
"""Generate the profile SVG assets (dark and light variants) into ../assets."""

import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"

THEMES = {
    "dark": {
        "bg": "#080E19", "panel": "#0E1928", "cyan": "#59D8ED", "emerald": "#36E4AD",
        "text": "#EDF6FF", "muted": "#A4B5C9", "border": "#253E53", "grid": "#253E53",
        "grid_opacity": "0.35", "glow_opacity": "0.22",
    },
    "light": {
        "bg": "#F4F8FB", "panel": "#FFFFFF", "cyan": "#0A7C91", "emerald": "#08805A",
        "text": "#0A1424", "muted": "#475A70", "border": "#C7D6E2", "grid": "#D5E1EA",
        "grid_opacity": "0.7", "glow_opacity": "0.12",
    },
}

SANS = "'Segoe UI', Inter, 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"

MOTION = """
    .pulse { animation: pulse 2.4s ease-in-out infinite; }
    .spin { animation: spin 48s linear infinite; }
    .spin-rev { animation: spin 72s linear infinite reverse; }
    .flow { stroke-dasharray: 6 10; animation: flow 1.6s linear infinite; }
    @keyframes pulse { 0%, 100% { opacity: 1; } 50% { opacity: 0.25; } }
    @keyframes spin { to { transform: rotate(360deg); } }
    @keyframes flow { to { stroke-dashoffset: -32; } }
    @media (prefers-reduced-motion: reduce) { .pulse, .spin, .spin-rev, .flow { animation: none; } }
"""


def defs(t, w, h):
    return f"""  <defs>
    <style>{MOTION}</style>
    <linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{t['cyan']}"/>
      <stop offset="1" stop-color="{t['emerald']}"/>
    </linearGradient>
    <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M40 0H0V40" fill="none" stroke="{t['grid']}" stroke-width="1"/>
    </pattern>
    <clipPath id="frame"><rect width="{w}" height="{h}" rx="20"/></clipPath>
  </defs>"""


def frame(t, w, h):
    return f"""  <rect width="{w}" height="{h}" rx="20" fill="{t['bg']}"/>
  <g clip-path="url(#frame)">
    <rect width="{w}" height="{h}" fill="url(#grid)" opacity="{t['grid_opacity']}"/>"""


def frame_end(t, w, h):
    return f"""  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="19.5" fill="none" stroke="{t['border']}"/>"""


def hexagon(cx, cy, r):
    pts = (f"{cx + r * math.cos(math.radians(a)):.1f},{cy + r * math.sin(math.radians(a)):.1f}"
           for a in range(-90, 270, 60))
    return " ".join(pts)


def hero(t):
    w, h, cx, cy = 1200, 420, 975, 205
    title = "Akın BİÇER, IT Coordinator and Software Developer"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">
  <title id="t">{title}</title>
  <desc id="d">Building software. Securing systems. Engineering better solutions.</desc>
{defs(t, w, h)}
  <defs>
    <radialGradient id="glow" cx="{cx / w:.3f}" cy="{cy / h:.3f}" r="0.42">
      <stop offset="0" stop-color="{t['cyan']}" stop-opacity="{t['glow_opacity']}"/>
      <stop offset="1" stop-color="{t['cyan']}" stop-opacity="0"/>
    </radialGradient>
  </defs>
{frame(t, w, h)}
    <rect width="{w}" height="{h}" fill="url(#glow)"/>
    <g fill="none" stroke="{t['border']}" stroke-width="1.5">
      <path d="M760 40 H820 L850 70 V120"/>
      <path d="M1170 120 H1120 L1090 150"/>
      <path d="M760 300 H800 L830 270"/>
      <path d="M1170 290 H1140 L1115 315"/>
    </g>
    <g fill="{t['cyan']}">
      <circle cx="850" cy="120" r="3"/><circle cx="1090" cy="150" r="3"/>
      <circle cx="830" cy="270" r="3"/><circle cx="1115" cy="315" r="3"/>
    </g>
    <g font-family="{MONO}" font-size="14" letter-spacing="2.5">
      <circle class="pulse" cx="70" cy="62" r="5" fill="{t['emerald']}"/>
      <text x="86" y="67" fill="{t['emerald']}">CYNEGEIRUS // ENGINEERING COMMAND CENTER</text>
      <text x="1136" y="67" fill="{t['muted']}" text-anchor="end">TR · ONLINE</text>
    </g>
    <text x="64" y="168" font-family="{SANS}" font-size="68" font-weight="800" letter-spacing="1" fill="{t['text']}">AKIN BİÇER</text>
    <text x="66" y="214" font-family="{SANS}" font-size="27" font-weight="600" fill="url(#accent)">IT Coordinator &amp; Software Developer</text>
    <g font-family="{SANS}" font-size="23" fill="{t['muted']}">
      <text x="66" y="266">Building software. Securing systems.</text>
      <text x="66" y="298">Engineering better solutions.</text>
    </g>
    <line x1="64" y1="338" x2="1136" y2="338" stroke="{t['border']}"/>
    <rect x="64" y="337" width="160" height="3" fill="url(#accent)"/>
    <g font-family="{MONO}" font-size="15" letter-spacing="2">
      <text x="64" y="378" fill="{t['muted']}">SOFTWARE / SECURITY / INFRASTRUCTURE / DEVOPS</text>
      <text x="1136" y="378" fill="{t['emerald']}" text-anchor="end">BUILD · SECURE · IMPROVE</text>
    </g>
    <g style="transform-origin: {cx}px {cy}px" class="spin">
      <circle cx="{cx}" cy="{cy}" r="138" fill="none" stroke="{t['cyan']}" stroke-opacity="0.45" stroke-width="1.5" stroke-dasharray="2 9"/>
      <circle cx="{cx}" cy="{cy - 138}" r="6" fill="{t['emerald']}"/>
    </g>
    <g style="transform-origin: {cx}px {cy}px" class="spin-rev">
      <circle cx="{cx}" cy="{cy}" r="108" fill="none" stroke="{t['cyan']}" stroke-opacity="0.5" stroke-width="1.5" stroke-dasharray="26 14"/>
    </g>
    <circle cx="{cx}" cy="{cy}" r="122" fill="none" stroke="{t['border']}" stroke-width="1.5"/>
    <g stroke="{t['cyan']}" stroke-opacity="0.6" stroke-width="1.5">
      <line x1="{cx - 160}" y1="{cy}" x2="{cx - 128}" y2="{cy}"/>
      <line x1="{cx + 128}" y1="{cy}" x2="{cx + 160}" y2="{cy}"/>
      <line x1="{cx}" y1="{cy + 128}" x2="{cx}" y2="{cy + 160}"/>
    </g>
    <circle cx="{cx - 122}" cy="{cy}" r="4.5" fill="{t['cyan']}"/>
    <circle cx="{cx + 122}" cy="{cy}" r="4.5" fill="{t['cyan']}"/>
    <polygon points="{hexagon(cx, cy, 78)}" fill="{t['panel']}" stroke="url(#accent)" stroke-width="3"/>
    <polygon points="{hexagon(cx, cy, 64)}" fill="none" stroke="{t['border']}" stroke-width="1.5"/>
    <text x="{cx}" y="{cy + 20}" font-family="{MONO}" font-size="56" font-weight="700" fill="url(#accent)" text-anchor="middle">AB</text>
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
     ("Web, desktop and API development", "with .NET, Python and TypeScript.")),
    ("02", "Cybersecurity", "shield",
     ("Hardened systems, identity, PKI", "and secure-by-default delivery.")),
    ("03", "IT Infrastructure", "server",
     ("Linux and Windows servers,", "networks and directory services.")),
    ("04", "DevOps & Automation", "loop",
     ("Containerized stacks, CI/CD", "and reproducible server setup.")),
]


def focus(t):
    w, h, pad, gap = 1200, 600, 32, 24
    cw, ch = (w - 2 * pad - gap) // 2, (h - 2 * pad - gap) // 2
    cards = []
    for i, (num, title, icon, desc) in enumerate(FOCUS):
        x, y = pad + (i % 2) * (cw + gap), pad + (i // 2) * (ch + gap)
        cards.append(f"""    <g transform="translate({x} {y})">
      <rect width="{cw}" height="{ch}" rx="16" fill="{t['panel']}" stroke="{t['border']}"/>
      <rect x="0" y="40" width="3" height="56" fill="url(#accent)"/>
      <text x="36" y="58" font-family="{MONO}" font-size="16" letter-spacing="3" fill="{t['cyan']}">{num} //</text>
      <g transform="translate({cw - 92} 28)">
        <rect width="64" height="64" rx="14" fill="{t['bg']}" stroke="{t['border']}"/>
        <g transform="translate(8 8)" fill="none" stroke="url(#accent)" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">{ICONS[icon]}</g>
      </g>
      <text x="36" y="124" font-family="{SANS}" font-size="32" font-weight="700" fill="{t['text']}">{title.replace('&', '&amp;')}</text>
      <g font-family="{SANS}" font-size="21" fill="{t['muted']}">
        <text x="36" y="172">{desc[0]}</text>
        <text x="36" y="204">{desc[1]}</text>
      </g>
    </g>""")
    names = ", ".join(f[1] for f in FOCUS).replace("&", "and")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t">
  <title id="t">Engineering focus: {names}</title>
{defs(t, w, h)}
{frame(t, w, h)}
{chr(10).join(cards)}
{frame_end(t, w, h)}
</svg>
"""


STEPS = [("RESEARCH", "understand"), ("DESIGN", "architect"), ("BUILD", "implement"),
         ("SECURE", "harden"), ("IMPROVE", "iterate")]


def philosophy(t):
    w, h, r = 1200, 240, 34
    xs = [120 + i * 240 for i in range(len(STEPS))]
    cy = 100
    links = "\n".join(
        f'    <line class="flow" x1="{a + r + 12}" y1="{cy}" x2="{b - r - 18}" y2="{cy}" stroke="{t["cyan"]}" stroke-width="2"/>\n'
        f'    <path d="M{b - r - 20} {cy - 6} l8 6 -8 6" fill="none" stroke="{t["cyan"]}" stroke-width="2"/>'
        for a, b in zip(xs, xs[1:]))
    nodes = "\n".join(f"""    <g>
      <circle cx="{x}" cy="{cy}" r="{r}" fill="{t['panel']}" stroke="url(#accent)" stroke-width="2.5"/>
      <text x="{x}" y="{cy + 6}" font-family="{MONO}" font-size="18" font-weight="700" fill="{t['cyan']}" text-anchor="middle">{i + 1:02d}</text>
      <text x="{x}" y="{cy + 74}" font-family="{SANS}" font-size="24" font-weight="800" letter-spacing="2" fill="{t['text']}" text-anchor="middle">{name}</text>
      <text x="{x}" y="{cy + 102}" font-family="{MONO}" font-size="15" fill="{t['muted']}" text-anchor="middle">{sub}</text>
    </g>""" for i, (x, (name, sub)) in enumerate(zip(xs, STEPS)))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t">
  <title id="t">Engineering philosophy: Research, Design, Build, Secure, Improve</title>
{defs(t, w, h)}
{frame(t, w, h)}
{links}
{nodes}
{frame_end(t, w, h)}
</svg>
"""


def footer(t):
    w, h = 1200, 170
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t">
  <title id="t">Build with purpose. Secure by design. Improve continuously.</title>
{defs(t, w, h)}
{frame(t, w, h)}
    <polygon points="{hexagon(600, 46, 18)}" fill="{t['panel']}" stroke="url(#accent)" stroke-width="2"/>
    <text x="600" y="52" font-family="{MONO}" font-size="14" font-weight="700" fill="url(#accent)" text-anchor="middle">AB</text>
    <text x="600" y="108" font-family="{SANS}" font-size="26" font-weight="600" fill="{t['text']}" text-anchor="middle">Build with purpose. Secure by design. Improve continuously.</text>
    <rect x="540" y="124" width="120" height="3" rx="1.5" fill="url(#accent)"/>
    <text x="600" y="152" font-family="{MONO}" font-size="13" letter-spacing="3" fill="{t['muted']}" text-anchor="middle">AKIN BİÇER · ENGINEERED IN TÜRKİYE</text>
{frame_end(t, w, h)}
</svg>
"""


def main():
    OUT.mkdir(exist_ok=True)
    for name, theme in THEMES.items():
        for part, build in (("hero", hero), ("focus", focus), ("philosophy", philosophy)):
            (OUT / f"{part}-{name}.svg").write_text(build(theme), encoding="utf-8")
    (OUT / "footer.svg").write_text(footer(THEMES["dark"]), encoding="utf-8")


if __name__ == "__main__":
    main()

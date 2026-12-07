#!/usr/bin/env python3
"""Generate the profile SVG assets (dark and light variants) into ../assets."""

from pathlib import Path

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
  <title id="t">Akın BİÇER, IT Coordinator and Software Developer</title>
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
    <text x="64" y="96" font-family="{MONO}" font-size="18"><tspan fill="{t['emerald']}">~/cynegeirus</tspan><tspan fill="{t['muted']}"> $ whoami</tspan></text>
    <text x="60" y="180" font-family="{SANS}" font-size="74" font-weight="800" fill="{t['text']}">Akın BİÇER</text>
    <text x="64" y="230" font-family="{SANS}" font-size="29" font-weight="600" fill="{t['cyan']}">IT Coordinator &amp; Software Developer</text>
    <g font-family="{SANS}" font-size="24" fill="{t['muted']}">
      <text x="64" y="292">Building software. Securing systems.</text>
      <text x="64" y="326">Engineering better solutions.</text>
    </g>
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
    </g>""")
    names = ", ".join(f[1] for f in FOCUS).replace("&", "and")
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


def main():
    OUT.mkdir(exist_ok=True)
    for name, theme in THEMES.items():
        for part, build in (("hero", hero), ("focus", focus), ("philosophy", philosophy)):
            (OUT / f"{part}-{name}.svg").write_text(build(theme), encoding="utf-8")
    (OUT / "footer.svg").write_text(footer(THEMES["dark"]), encoding="utf-8")


if __name__ == "__main__":
    main()

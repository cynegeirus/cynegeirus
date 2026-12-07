# Profile guide

## Installation guide

1. The repository name must match the GitHub username (`cynegeirus/cynegeirus`) and be **public** for the README to show on the profile.
2. Edit colors, text or cards in `scripts/build_assets.py`.
3. Regenerate the assets:

   ```bash
   python3 scripts/build_assets.py
   ```

4. Optional visual check: `rsvg-convert assets/hero-dark.svg -o /tmp/hero.png`.
5. Commit the script and the generated `assets/` together.

The assets need no JavaScript, no external fonts and no third-party services. Animations stop when the viewer prefers reduced motion.

## Repository structure

```text
.
├── README.md                  # profile page
├── LICENSE
├── assets/                    # generated, do not edit by hand
│   ├── hero-dark.svg / hero-light.svg
│   ├── now-dark.svg / now-light.svg
│   ├── focus-dark.svg / focus-light.svg
│   ├── journey-dark.svg / journey-light.svg
│   ├── stack-dark.svg / stack-light.svg
│   ├── philosophy-dark.svg / philosophy-light.svg
│   ├── footer.svg
│   └── connect/               # contact dock segments, <channel>-dark|light.svg
├── scripts/
│   ├── build_assets.py        # single source for every asset and both themes
│   └── simple_icons.py        # brand glyphs (Simple Icons, CC0)
├── docs/
│   └── GUIDE.md
└── .github/workflows/ci.yml   # secret scan, link check, commit lint
```

## Theme

| Token | Dark | Light |
| :--- | :--- | :--- |
| Background | `#080E19` | `#F4F8FB` |
| Panel | `#0E1928` | `#FFFFFF` |
| Cyan accent | `#59D8ED` | `#0A7C91` |
| Emerald accent | `#36E4AD` | `#08805A` |
| Text | `#EDF6FF` | `#0A1424` |
| Muted text | `#A4B5C9` | `#475A70` |
| Border | `#253E53` | `#C7D6E2` |

Dark or light variants are chosen with `<picture>` and `prefers-color-scheme`.

## Credits

Brand icons in `scripts/simple_icons.py` come from [Simple Icons](https://simpleicons.org) v16.40.0 (CC0-1.0). Brands without an icon there use a monogram tile. Brand colors that fall below 3:1 contrast on the theme background are drawn in the theme text color.

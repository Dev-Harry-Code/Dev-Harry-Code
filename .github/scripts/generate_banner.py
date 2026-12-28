#!/usr/bin/env python3
"""Generate an animated pixel-grid banner SVG for Dev-Harry-Code."""

from pathlib import Path

WIDTH = 960
HEIGHT = 208
CELL = 8
COLS = WIDTH // CELL   # 120
ROWS = HEIGHT // CELL  # 26

# Clean bold 5x7 pixel font, scaled 2x vertically (14 rows) and customized for crispness
FONT_5X7 = {
    "D": [
        "11110",
        "10001",
        "10001",
        "10001",
        "10001",
        "10001",
        "11110",
    ],
    "E": [
        "11111",
        "10000",
        "10000",
        "11110",
        "10000",
        "10000",
        "11111",
    ],
    "V": [
        "10001",
        "10001",
        "10001",
        "10001",
        "01010",
        "01010",
        "00100",
    ],
    "-": [
        "000",
        "000",
        "000",
        "111",
        "000",
        "000",
        "000",
    ],
    "H": [
        "10001",
        "10001",
        "10001",
        "11111",
        "10001",
        "10001",
        "10001",
    ],
    "A": [
        "01110",
        "10001",
        "10001",
        "11111",
        "10001",
        "10001",
        "10001",
    ],
    "R": [
        "11110",
        "10001",
        "10001",
        "11110",
        "10100",
        "10010",
        "10001",
    ],
    "Y": [
        "10001",
        "10001",
        "01010",
        "00100",
        "00100",
        "00100",
        "00100",
    ],
    "C": [
        "01111",
        "10000",
        "10000",
        "10000",
        "10000",
        "10000",
        "01111",
    ],
    "O": [
        "01110",
        "10001",
        "10001",
        "10001",
        "10001",
        "10001",
        "01110",
    ],
}

TEXT = "DEV-HARRY-CODE"
SCALE_X = 1
SCALE_Y = 2
GAP = 2


def build_text_mask(text: str) -> set[tuple[int, int]]:
    # Scale glyphs horizontally to 1 (Wait: let's check width!)
    # With 12 letters * 5 + 2 hyphens * 3 = 66 cols
    # Let's see if we can thicken strokes or use a wider layout:
    # Actually 12*6 + 2*4 + 13*2 = 72 + 8 + 26 = 106 cols!
    glyph_w_map = {}
    for ch, rows in FONT_5X7.items():
        # Double width for 1px -> make bold, or just scale nicely
        glyph_w_map[ch] = len(rows[0])

    # Let's render each glyph horizontally at scale 1 with 1px gap?
    # Better: use a custom 6-wide bold width for letters, 4-wide for '-'
    # Total = 12 * 6 + 2 * 4 + 13 * 1 = 72 + 8 + 13 = 93 cols (Wait: 13*2 = 26 -> 106 cols!)
    total_w = 0
    for i, ch in enumerate(text):
        total_w += (6 if ch != "-" else 4)
        if i < len(text) - 1:
            total_w += GAP

    text_h = 7 * SCALE_Y  # 14 rows
    start_x = (COLS - total_w) // 2
    start_y = (ROWS - text_h) // 2

    mask: set[tuple[int, int]] = set()
    cx = start_x
    for ch in text:
        rows = FONT_5X7[ch]
        w_raw = len(rows[0])
        target_w = 6 if ch != "-" else 4
        for r_idx, row_str in enumerate(rows):
            for c_idx in range(target_w):
                # Map target column back to raw glyph column to keep it crisp and slightly bolder
                src_c = int(c_idx * w_raw / target_w)
                if row_str[src_c] == "1":
                    for sy in range(SCALE_Y):
                        mask.add((cx + c_idx, start_y + r_idx * SCALE_Y + sy))
        cx += target_w + GAP
    return mask


def generate_svg(out_path: Path) -> None:
    mask = build_text_mask(TEXT)
    max_diag = (COLS - 1) + (ROWS - 1)  # 144

    delay_css = "\n".join(
        f".d{d:03d}{{animation-delay:{d * 0.020:.3f}s,{4.0 + d * 0.020:.3f}s}}"
        for d in range(max_diag + 1)
    )

    rects: list[str] = []
    for r in range(ROWS):
        for c in range(COLS):
            cls = "w" if (c, r) in mask else "r"
            v = (c * 3 + r * 5) % 4
            d = c + r
            x = c * CELL + 0.5
            y = r * CELL + 0.5
            rects.append(
                f'<rect class="{cls} v{v} d{d:03d}" x="{x:g}" y="{y:g}" width="7" height="7" rx="1"/>'
            )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="100%" role="img" aria-label="DEV-HARRY-CODE animated pixel-grid banner">
<defs>
  <clipPath id="frame-clip"><rect x="0" y="0" width="{WIDTH}" height="{HEIGHT}" rx="10" ry="10"/></clipPath>
  <pattern id="grid-slots" width="8" height="8" patternUnits="userSpaceOnUse"><rect x="0.5" y="0.5" width="7" height="7" rx="1" fill="#07101f"/></pattern>
  <linearGradient id="top-sheen" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0%" stop-color="#38bdf8" stop-opacity="0"/>
    <stop offset="20%" stop-color="#38bdf8" stop-opacity=".75"/>
    <stop offset="50%" stop-color="#60a5fa" stop-opacity=".9"/>
    <stop offset="80%" stop-color="#818cf8" stop-opacity=".75"/>
    <stop offset="100%" stop-color="#818cf8" stop-opacity="0"/>
  </linearGradient>
</defs>
<style>
.r{{fill:#1d4ed8}}
.w{{fill:#ffffff}}
.r,.w{{transform-box:fill-box;transform-origin:center;animation-duration:1.1s,3.6s;animation-iteration-count:1,infinite;animation-fill-mode:both,none;animation-timing-function:cubic-bezier(0.16,1,0.3,1),ease-in-out;transition:fill .16s ease,scale .16s ease}}
.r.v0{{animation-name:fly0,waveR}}
.r.v1{{animation-name:fly1,waveR}}
.r.v2{{animation-name:fly2,waveR}}
.r.v3{{animation-name:fly3,waveR}}
.w.v0{{animation-name:fly0,waveW}}
.w.v1{{animation-name:fly1,waveW}}
.w.v2{{animation-name:fly2,waveW}}
.w.v3{{animation-name:fly3,waveW}}
@keyframes fly0{{0%{{opacity:0;transform:translate(-115px,-92px) scale(0.35)}}18%{{opacity:1;transform:translate(-86px,-69px) scale(0.55)}}100%{{opacity:1;transform:translate(0,0) scale(1)}}}}
@keyframes fly1{{0%{{opacity:0;transform:translate(-92px,-132px) scale(0.35)}}18%{{opacity:1;transform:translate(-69px,-99px) scale(0.55)}}100%{{opacity:1;transform:translate(0,0) scale(1)}}}}
@keyframes fly2{{0%{{opacity:0;transform:translate(-142px,-96px) scale(0.35)}}18%{{opacity:1;transform:translate(-106px,-72px) scale(0.55)}}100%{{opacity:1;transform:translate(0,0) scale(1)}}}}
@keyframes fly3{{0%{{opacity:0;transform:translate(-106px,-118px) scale(0.35)}}18%{{opacity:1;transform:translate(-79px,-88px) scale(0.55)}}100%{{opacity:1;transform:translate(0,0) scale(1)}}}}
@keyframes waveR{{0%,32%,100%{{translate:0 0;scale:1;fill:#1d4ed8}}6%{{translate:0 1.4px;scale:0.74;fill:#1e3a8a}}15%{{translate:-1.5px -5.5px;scale:1.20;fill:#38bdf8}}24%{{translate:0 1px;scale:0.94;fill:#2563eb}}}}
@keyframes waveW{{0%,32%,100%{{translate:0 0;scale:1;fill:#ffffff}}6%{{translate:0 1.2px;scale:0.86;fill:#dbeafe}}15%{{translate:-1.5px -5.5px;scale:1.16;fill:#ffffff}}24%{{translate:0 0.8px;scale:0.96;fill:#eff6ff}}}}
@media (hover:hover) and (pointer:fine){{
rect.r:hover,rect.r:active{{fill:#38bdf8;scale:1.25}}
rect.w:hover,rect.w:active{{fill:#93c5fd;scale:1.25}}
}}
{delay_css}
@media (prefers-reduced-motion:reduce){{.r,.w{{animation:none!important;opacity:1!important;transform:none!important;translate:0 0!important;scale:1!important}}}}
</style>
<rect width="{WIDTH}" height="{HEIGHT}" rx="10" fill="#050814"/>
<g clip-path="url(#frame-clip)">
  <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#grid-slots)"/>
  <g>
{chr(10).join(rects)}
  </g>
  <path d="M24,2.5 H936" stroke="url(#top-sheen)" stroke-width="1.6" opacity=".8"/>
</g>
</svg>
"""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(svg, encoding="utf-8")
    print(f"Wrote {out_path} ({len(svg)} bytes, {len(mask)} white text cells)")


if __name__ == "__main__":
    generate_svg(Path("assets/dev-harry-code-banner.svg"))

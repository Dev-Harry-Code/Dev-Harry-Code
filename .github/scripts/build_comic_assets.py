#!/usr/bin/env python3
"""Generate custom Marvel/Comic-book halftone & duotone SVG assets for Dev-Harry-Code."""

from pathlib import Path

ASSETS_DIR = Path("assets")


def write_svg(name: str, content: str) -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    path = ASSETS_DIR / name
    path.write_text(content.strip() + "\n", encoding="utf-8")
    print(f"Wrote {path} ({len(content)} bytes)")


def make_section_banner(filename: str, issue: str, title: str, subtitle: str, accent: str = "#dc2626") -> None:
    safe_issue = issue.replace("&", "&amp;")
    safe_title = title.replace("&", "&amp;")
    safe_subtitle = subtitle.replace("&", "&amp;")
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 64" width="100%" role="img" aria-label="{safe_issue} {safe_title}">
  <defs>
    <pattern id="ht-sec-{issue.replace(' ', '').replace('#', '')}" width="10" height="10" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1.4" fill="#3f3f46" opacity="0.55"/>
      <circle cx="7" cy="7" r="1.0" fill="#52525b" opacity="0.35"/>
    </pattern>
    <pattern id="mesh-{issue.replace(' ', '').replace('#', '')}" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <line x1="0" y1="0" x2="0" y2="6" stroke="#27272a" stroke-width="1"/>
    </pattern>
  </defs>
  <!-- Hard ink shadow -->
  <rect x="6" y="8" width="948" height="48" fill="#000000" transform="skewX(-8) translate(4,0)"/>
  <!-- Main panel -->
  <g transform="skewX(-8) translate(4,0)">
    <rect x="2" y="4" width="948" height="48" fill="#18181b" stroke="#f4f4f5" stroke-width="2.5"/>
    <rect x="2" y="4" width="948" height="48" fill="url(#ht-sec-{issue.replace(' ', '').replace('#', '')})"/>
    <!-- Right diagonal mesh -->
    <polygon points="720,4 950,4 950,52 670,52" fill="url(#mesh-{issue.replace(' ', '').replace('#', '')})" opacity="0.9"/>
    <!-- Accent issue block -->
    <polygon points="2,4 148,4 128,52 2,52" fill="{accent}"/>
    <line x1="148" y1="4" x2="128" y2="52" stroke="#f4f4f5" stroke-width="2.5"/>
    <!-- Speed lines -->
    <line x1="760" y1="16" x2="928" y2="16" stroke="{accent}" stroke-width="2" opacity="0.85"/>
    <line x1="800" y1="28" x2="928" y2="28" stroke="#f4f4f5" stroke-width="1.5" opacity="0.5"/>
    <line x1="780" y1="40" x2="928" y2="40" stroke="#71717a" stroke-width="1.5" opacity="0.6"/>
  </g>
  <text x="26" y="34" fill="#ffffff" font-family="Impact, 'Arial Black', system-ui, sans-serif" font-size="18" letter-spacing="1.5">{safe_issue}</text>
  <text x="168" y="31" fill="#ffffff" font-family="Impact, 'Arial Black', system-ui, sans-serif" font-size="22" letter-spacing="2">{safe_title}</text>
  <text x="168" y="46" fill="#a1a1aa" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" letter-spacing="1.2">{safe_subtitle}</text>
</svg>"""
    write_svg(filename, svg)


def make_hero_card() -> None:
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 176" width="100%" role="img" aria-label="Harshal Sharma comic origin dossier">
  <defs>
    <pattern id="benday-hero" width="12" height="12" patternUnits="userSpaceOnUse">
      <circle cx="3" cy="3" r="2.1" fill="#27272a"/>
      <circle cx="9" cy="9" r="1.4" fill="#3f3f46" opacity="0.65"/>
    </pattern>
    <pattern id="benday-red" width="8" height="8" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1.5" fill="#7f1d1d" opacity="0.55"/>
    </pattern>
    <linearGradient id="duotone-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#09090b"/>
      <stop offset="65%" stop-color="#18181b"/>
      <stop offset="100%" stop-color="#27272a"/>
    </linearGradient>
    <clipPath id="hero-clip">
      <rect x="6" y="6" width="942" height="158"/>
    </clipPath>
  </defs>

  <!-- Hard comic drop shadow -->
  <rect x="12" y="12" width="942" height="158" fill="#000000"/>
  <!-- Main panel frame -->
  <rect x="6" y="6" width="942" height="158" fill="url(#duotone-bg)" stroke="#f4f4f5" stroke-width="3"/>

  <g clip-path="url(#hero-clip)">
    <!-- Halftone base layer -->
    <rect x="6" y="6" width="942" height="158" fill="url(#benday-hero)"/>
    <!-- Duotone diagonal slash panel on right -->
    <polygon points="620,6 948,6 948,164 560,164" fill="#dc2626" opacity="0.16"/>
    <polygon points="620,6 948,6 948,164 560,164" fill="url(#benday-red)"/>
    <line x1="620" y1="6" x2="560" y2="164" stroke="#f4f4f5" stroke-width="2" opacity="0.35"/>
    <!-- Speed lines radiating on right -->
    <line x1="640" y1="24" x2="948" y2="6" stroke="#f4f4f5" stroke-width="1.2" opacity="0.25"/>
    <line x1="630" y1="54" x2="948" y2="42" stroke="#dc2626" stroke-width="2" opacity="0.45"/>
    <line x1="610" y1="90" x2="948" y2="96" stroke="#f4f4f5" stroke-width="1.5" opacity="0.25"/>
    <line x1="590" y1="126" x2="948" y2="148" stroke="#dc2626" stroke-width="2" opacity="0.45"/>
    <!-- Top yellow comic caption ribbon -->
    <polygon points="6,6 270,6 254,32 6,32" fill="#fbbf24" stroke="#09090b" stroke-width="2"/>
    <text x="18" y="24" fill="#09090b" font-family="Impact, 'Arial Black', system-ui, sans-serif" font-size="13.5" letter-spacing="1.4">EARTH-2026 // ORIGIN FILE</text>

    <!-- Main title block -->
    <text x="28" y="76" fill="#ffffff" font-family="Impact, 'Arial Black', system-ui, sans-serif" font-size="40" letter-spacing="2.5">HARSHAL SHARMA</text>
    <text x="28" y="102" fill="#ef4444" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="14" font-weight="700" letter-spacing="2">ALIAS: MATRIX PROGRAMMER // @DEV-HARRY-CODE</text>

    <!-- Info strips -->
    <rect x="28" y="116" width="230" height="28" fill="#09090b" stroke="#52525b" stroke-width="1.5"/>
    <text x="40" y="134" fill="#e4e4e7" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11.5">B.TECH CS (AI &amp; ML) @ JIET</text>

    <rect x="268" y="116" width="180" height="28" fill="#09090b" stroke="#52525b" stroke-width="1.5"/>
    <text x="280" y="134" fill="#e4e4e7" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11.5">JODHPUR, INDIA</text>

    <rect x="458" y="116" width="185" height="28" fill="#09090b" stroke="#52525b" stroke-width="1.5"/>
    <text x="470" y="134" fill="#e4e4e7" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11.5">EX-PRES. IT @ DPSJ</text>

    <!-- Right-side comic stamp box -->
    <g transform="translate(684, 32)">
      <rect x="5" y="5" width="234" height="106" fill="#000000"/>
      <rect x="0" y="0" width="234" height="106" fill="#09090b" stroke="#f4f4f5" stroke-width="2.5"/>
      <rect x="0" y="0" width="234" height="26" fill="#dc2626"/>
      <text x="12" y="18" fill="#ffffff" font-family="Impact, 'Arial Black', system-ui, sans-serif" font-size="13" letter-spacing="1.5">STATUS // ACTIVE BUILDER</text>
      <text x="14" y="49" fill="#f4f4f5" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11.5" font-weight="700">CLASS: FULL-STACK + AI/ML</text>
      <text x="14" y="69" fill="#a1a1aa" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11">STACK: NEXT.JS / WEBGL / PY</text>
      <text x="14" y="89" fill="#fbbf24" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11" font-weight="700">NAT. IT FEST PRESENTER</text>
    </g>
  </g>
</svg>"""
    write_svg("comic-hero-card.svg", svg)


def make_build_card(
    filename: str,
    issue: str,
    title: str,
    line1: str,
    line2: str,
    tags: list[str],
    accent: str = "#dc2626",
) -> None:
    safe_title = title.replace("&", "&amp;")
    safe_line1 = line1.replace("&", "&amp;")
    safe_line2 = line2.replace("&", "&amp;")
    tag_svg = []
    tx = 20
    for tag in tags:
        safe_tag = tag.replace("&", "&amp;")
        w = max(56, len(tag) * 7.8 + 18)
        tag_svg.append(
            f'<rect x="{tx}" y="138" width="{w:.0f}" height="24" fill="#09090b" stroke="#52525b" stroke-width="1.2"/>'
            f'<text x="{tx + w / 2:.1f}" y="154" text-anchor="middle" fill="#e4e4e7" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="700">{safe_tag}</text>'
        )
        tx += w + 8

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 468 184" width="100%" role="img" aria-label="{safe_title}">
  <defs>
    <pattern id="ht-{issue.replace('#', '')}" width="10" height="10" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1.5" fill="#27272a"/>
      <circle cx="7" cy="7" r="1.1" fill="#3f3f46" opacity="0.6"/>
    </pattern>
    <clipPath id="clip-{issue.replace('#', '')}">
      <rect x="4" y="4" width="456" height="172"/>
    </clipPath>
  </defs>
  <!-- Hard ink shadow -->
  <rect x="10" y="10" width="456" height="172" fill="#000000"/>
  <!-- Panel frame -->
  <rect x="4" y="4" width="456" height="172" fill="#18181b" stroke="#f4f4f5" stroke-width="2.5"/>
  <g clip-path="url(#clip-{issue.replace('#', '')})">
    <rect x="4" y="4" width="456" height="172" fill="url(#ht-{issue.replace('#', '')})"/>
    <!-- Header stripe -->
    <rect x="4" y="4" width="456" height="36" fill="#09090b" stroke="#f4f4f5" stroke-width="1.5"/>
    <polygon points="4,4 96,4 82,40 4,40" fill="{accent}"/>
    <text x="16" y="27" fill="#ffffff" font-family="Impact, 'Arial Black', system-ui, sans-serif" font-size="14" letter-spacing="1.2">{issue}</text>
    <text x="104" y="28" fill="#ffffff" font-family="Impact, 'Arial Black', system-ui, sans-serif" font-size="19" letter-spacing="1.4">{safe_title}</text>
    <!-- Diagonal corner burst -->
    <polygon points="390,176 460,116 460,176" fill="{accent}" opacity="0.22"/>
    <line x1="390" y1="176" x2="460" y2="116" stroke="{accent}" stroke-width="2" opacity="0.7"/>
    <!-- Description lines -->
    <text x="20" y="76" fill="#e4e4e7" font-family="ui-sans-serif, system-ui, sans-serif" font-size="13.5" font-weight="600">{safe_line1}</text>
    <text x="20" y="98" fill="#a1a1aa" font-family="ui-sans-serif, system-ui, sans-serif" font-size="12.5">{safe_line2}</text>
    <!-- Divider -->
    <line x1="20" y1="120" x2="438" y2="120" stroke="#3f3f46" stroke-width="1.5" stroke-dasharray="6,4"/>
    <!-- Tags -->
    {''.join(tag_svg)}
  </g>
</svg>"""
    write_svg(filename, svg)


def make_quote_panel() -> None:
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 112" width="100%" role="img" aria-label="Comic transmission quote">
  <defs>
    <pattern id="ht-quote" width="10" height="10" patternUnits="userSpaceOnUse">
      <circle cx="2.5" cy="2.5" r="1.5" fill="#27272a"/>
    </pattern>
  </defs>
  <rect x="10" y="10" width="942" height="92" fill="#000000"/>
  <rect x="4" y="4" width="942" height="92" fill="#18181b" stroke="#f4f4f5" stroke-width="2.5"/>
  <rect x="4" y="4" width="942" height="92" fill="url(#ht-quote)"/>
  <!-- Caption box top-left -->
  <polygon points="4,4 220,4 206,28 4,28" fill="#fbbf24" stroke="#09090b" stroke-width="2"/>
  <text x="16" y="21" fill="#09090b" font-family="Impact, 'Arial Black', system-ui, sans-serif" font-size="12.5" letter-spacing="1.4">NARRATOR // TRANSMISSION</text>
  <!-- Quote text -->
  <text x="475" y="56" text-anchor="middle" fill="#ffffff" font-family="Impact, 'Arial Black', system-ui, sans-serif" font-size="22" letter-spacing="1.2">“FIRST, SOLVE THE PROBLEM. THEN, WRITE THE CODE.”</text>
  <text x="475" y="80" text-anchor="middle" fill="#ef4444" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="12" font-weight="700" letter-spacing="1.5">— JOHN JOHNSON // COMPILED FOR EARTH-2026</text>
</svg>"""
    write_svg("comic-quote-panel.svg", svg)


def make_footer() -> None:
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 68" width="100%" role="img" aria-label="End of issue footer">
  <defs>
    <pattern id="ht-foot" width="10" height="10" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1.8" fill="#3f3f46" opacity="0.55"/>
      <circle cx="7" cy="7" r="1.2" fill="#27272a"/>
    </pattern>
  </defs>
  <rect x="6" y="8" width="948" height="52" fill="#000000"/>
  <rect x="2" y="4" width="948" height="52" fill="#09090b" stroke="#f4f4f5" stroke-width="2.5"/>
  <rect x="2" y="4" width="948" height="52" fill="url(#ht-foot)"/>
  <polygon points="2,4 230,4 210,56 2,56" fill="#dc2626"/>
  <text x="20" y="36" fill="#ffffff" font-family="Impact, 'Arial Black', system-ui, sans-serif" font-size="17" letter-spacing="2">TO BE CONTINUED...</text>
  <text x="928" y="36" text-anchor="end" fill="#a1a1aa" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="12" letter-spacing="1.4">DEVHARRYCODE // JODHPUR, IN // 2026</text>
</svg>"""
    write_svg("comic-footer.svg", svg)


def main() -> None:
    make_hero_card()
    make_section_banner("comic-sec-origin.svg", "ISSUE #01", "ORIGIN & TERMINAL", "DEVHARRYCODE@MATRIX : ~ (-ZSH)", "#dc2626")
    make_section_banner("comic-sec-builds.svg", "ISSUE #02", "FEATURED BUILDS", "LIVE DEPLOYMENTS & OPEN-SOURCE REPOS", "#dc2626")
    make_section_banner("comic-sec-arsenal.svg", "ISSUE #03", "ARSENAL & TECH STACK", "LANGUAGES, FRAMEWORKS & AI WORKFLOWS", "#dc2626")
    make_section_banner("comic-sec-telemetry.svg", "ISSUE #04", "BATTLE TELEMETRY", "GITHUB STATS, LANGUAGES & STREAK", "#dc2626")
    make_section_banner("comic-sec-activity.svg", "ISSUE #05", "ACTIVITY LOG", "CONTRIBUTION GRID & SNAKE", "#dc2626")

    make_build_card(
        "comic-card-spa.svg",
        "NO. 01",
        "SOMETHING POTENTIALLY ABSOLUTE",
        "Flagship JavaScript build & creative experiment",
        "Exploring ambitious interactive web architecture.",
        ["JAVASCRIPT", "WEB APP", "OPEN SOURCE"],
        "#dc2626",
    )
    make_build_card(
        "comic-card-portfolio.svg",
        "NO. 02",
        "DEVHARRYCODE PORTFOLIO",
        "Interactive 3D Liquid-Glass developer portfolio",
        "Custom WebGL mouse shaders & macOS -zsh terminal.",
        ["NEXT.JS", "TYPESCRIPT", "THREE.JS", "WEBGL"],
        "#dc2626",
    )
    make_build_card(
        "comic-card-samadhan.svg",
        "NO. 03",
        "SAMADHAN.AI PROTOTYPE",
        "AI-powered civic issue reporting & triage platform",
        "Built for rapid citizen submissions & live tracking.",
        ["TYPESCRIPT", "REACT", "AI WORKFLOW", "VERCEL"],
        "#52525b",
    )
    make_build_card(
        "comic-card-scrappy.svg",
        "NO. 04",
        "SCRAPPY",
        "Web app for curating & filtering high-signal",
        "developer content streams in one focused feed.",
        ["TYPESCRIPT", "FULL-STACK"],
        "#52525b",
    )

    make_quote_panel()
    make_footer()


if __name__ == "__main__":
    main()

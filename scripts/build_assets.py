"""Generate the pixel-art SVGs used by README.md.

Run: python3 scripts/build_assets.py
Writes assets/banner.svg and assets/cards/*.svg. Output is deterministic.
"""

from __future__ import annotations

import random
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

FONT = "'JetBrains Mono','SFMono-Regular',Menlo,Consolas,'Liberation Mono',monospace"
CHAR_W = 0.62  # approx monospace advance as a fraction of font size

# Palette
SKY_TOP = "#140b26"
SKY_MID = "#2a1650"
SKY_LOW = "#4a2275"
BORDER = "#a78bfa"
TEXT = "#f5f3ff"
ACCENT = "#c084fc"
SOFT = "#d8b4fe"
MUTED = "#c9c2d9"
CHIP_BG = "#2b1a48"
CHIP_STROKE = "#7c5bbf"


def text_w(s: str, size: float) -> float:
    return len(s) * size * CHAR_W


def stars(rng: random.Random, w: int, h: int, n: int, x0=0, y0=0, twinkle=0.3) -> str:
    out = []
    for i in range(n):
        x = x0 + rng.randrange(0, w)
        y = y0 + rng.randrange(0, h)
        s = rng.choice([2, 2, 2, 3, 4])
        op = rng.choice([0.5, 0.7, 0.9, 1])
        color = rng.choice(["#ffffff", "#e9d5ff", "#f5d0fe", "#ddd6fe"])
        anim = ""
        if rng.random() < twinkle:
            dur = rng.uniform(2.5, 5.5)
            anim = (
                f'<animate attributeName="opacity" values="{op};0.15;{op}" '
                f'dur="{dur:.1f}s" begin="{rng.uniform(0, 4):.1f}s" repeatCount="indefinite"/>'
            )
        out.append(
            f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{color}" opacity="{op}">{anim}</rect>'
        )
        if s == 4 and rng.random() < 0.5:  # little cross sparkle
            out.append(
                f'<rect x="{x - 3}" y="{y + 1}" width="10" height="2" fill="{color}" opacity="{op * 0.6:.2f}"/>'
                f'<rect x="{x + 1}" y="{y - 3}" width="2" height="10" fill="{color}" opacity="{op * 0.6:.2f}"/>'
            )
    return "".join(out)


def pixel_cloud(x: int, y: int, scale: int, color: str, opacity: float) -> str:
    # A cloud drawn on a coarse grid
    shape = [
        "....XXXX......",
        "..XXXXXXXX.XX.",
        ".XXXXXXXXXXXXX",
        "XXXXXXXXXXXXXX",
        ".XXXXXXXXXXXX.",
    ]
    out = []
    for r, row in enumerate(shape):
        for c, ch in enumerate(row):
            if ch == "X":
                out.append(
                    f'<rect x="{x + c * scale}" y="{y + r * scale}" width="{scale}" height="{scale}"/>'
                )
    return f'<g fill="{color}" opacity="{opacity}">{"".join(out)}</g>'


def moon(cx: int, cy: int, r: int) -> str:
    return (
        f'<circle cx="{cx}" cy="{cy}" r="{r + 10}" fill="#e9d5ff" opacity="0.08"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{r + 4}" fill="#e9d5ff" opacity="0.12"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ede4ff"/>'
        f'<circle cx="{cx - r * 0.35:.0f}" cy="{cy - r * 0.3:.0f}" r="{r * 0.18:.0f}" fill="#c9b3ec"/>'
        f'<circle cx="{cx + r * 0.2:.0f}" cy="{cy + r * 0.35:.0f}" r="{r * 0.12:.0f}" fill="#c9b3ec"/>'
        f'<circle cx="{cx - r * 0.1:.0f}" cy="{cy + r * 0.1:.0f}" r="{r * 0.08:.0f}" fill="#c9b3ec"/>'
    )


def skyline(
    rng: random.Random,
    x0: int,
    x1: int,
    base: int,
    height_fn,
    color: str,
    window_colors: list[str],
    window_rate: float,
    px: int = 3,
) -> str:
    out = []
    x = x0
    while x < x1:
        bw = rng.choice([18, 24, 30, 36, 42])
        h = int(height_fn((x + bw / 2 - x0) / (x1 - x0)) * rng.uniform(0.7, 1.15))
        h = max(h - h % px, px * 4)
        top = base - h
        out.append(f'<rect x="{x}" y="{top}" width="{bw}" height="{h}" fill="{color}"/>')
        # roof details
        if rng.random() < 0.3:
            out.append(f'<rect x="{x + bw // 2 - 1}" y="{top - 9}" width="2" height="9" fill="{color}"/>')
        elif rng.random() < 0.3:
            out.append(f'<rect x="{x + 3}" y="{top - 6}" width="{bw - 6}" height="6" fill="{color}"/>')
        # windows
        for wy in range(top + 6, base - 6, 9):
            for wx in range(x + 4, x + bw - 6, 7):
                if rng.random() < window_rate:
                    c = rng.choice(window_colors)
                    anim = ""
                    if rng.random() < 0.06:
                        anim = (
                            f'<animate attributeName="opacity" values="1;1;0.1;1" '
                            f'dur="{rng.uniform(4, 9):.1f}s" begin="{rng.uniform(0, 5):.1f}s" repeatCount="indefinite"/>'
                        )
                    out.append(f'<rect x="{wx}" y="{wy}" width="3" height="4" fill="{c}">{anim}</rect>')
        x += bw + rng.choice([0, 0, 2, 4])
    return "".join(out)


def pixel_frame(w: int, h: int, inset: int, color: str) -> str:
    """Stepped pixel corners, like a retro UI window."""
    s = 4
    out = []
    for cx, cy, dx, dy in [
        (inset, inset, 1, 1),
        (w - inset, inset, -1, 1),
        (inset, h - inset, 1, -1),
        (w - inset, h - inset, -1, -1),
    ]:
        for i, (a, b) in enumerate([(0, 0), (1, 0), (2, 0), (0, 1), (0, 2)]):
            x = cx + a * s * dx - (s if dx < 0 else 0)
            y = cy + b * s * dy - (s if dy < 0 else 0)
            out.append(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{color}"/>')
    return "".join(out)


def chip(x: float, y: float, label: str, size: float = 11, pad: float = 9, h: float = 20,
         fill=CHIP_BG, stroke=CHIP_STROKE, color=SOFT, upper=True) -> tuple[str, float]:
    label = label.upper() if upper else label
    w = text_w(label, size) + pad * 2
    svg = (
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="{h / 2}" fill="{fill}" stroke="{stroke}"/>'
        f'<text x="{x + w / 2:.1f}" y="{y + h / 2 + size * 0.36:.1f}" text-anchor="middle" '
        f'font-size="{size}" fill="{color}" font-weight="700" letter-spacing="0.3">{escape(label)}</text>'
    )
    return svg, w


def chip_row(labels: list[str], cx: float, y: float, gap: float = 8, **kw) -> str:
    size = kw.get("size", 11)
    pad = kw.get("pad", 9)
    upper = kw.get("upper", True)
    widths = [text_w(l.upper() if upper else l, size) + pad * 2 for l in labels]
    total = sum(widths) + gap * (len(labels) - 1)
    x = cx - total / 2
    out = []
    for l, w in zip(labels, widths):
        svg, _ = chip(x, y, l, **kw)
        out.append(svg)
        x += w + gap
    return "".join(out)


# ---------------------------------------------------------------- banner

def banner() -> str:
    W, H = 1000, 300
    rng = random.Random(7)
    focus = ["AI Agents", "RAG + Evals", "Simulation", "Full-stack Web"]
    glyphs = ["#c084fc", "#f0abfc", "#a5b4fc", "#fda4af"]

    # Focus bar: segments separated by dividers
    size = 13
    seg_pad = 18
    seg_ws = [text_w(t, size) + 16 + seg_pad * 2 for t in focus]  # 16 = glyph + gap
    bar_w = sum(seg_ws)
    bar_x = W / 2 - bar_w / 2
    bar_y, bar_h = 178, 34
    bar = [
        f'<rect x="{bar_x:.1f}" y="{bar_y}" width="{bar_w:.1f}" height="{bar_h}" rx="17" '
        f'fill="#1d1236" fill-opacity="0.85" stroke="{BORDER}" stroke-opacity="0.7"/>'
    ]
    x = bar_x
    for i, (t, w) in enumerate(zip(focus, seg_ws)):
        gx = x + seg_pad
        gy = bar_y + bar_h / 2 - 5
        bar.append(f'<rect x="{gx:.1f}" y="{gy:.1f}" width="10" height="10" fill="{glyphs[i]}"/>')
        bar.append(f'<rect x="{gx + 3:.1f}" y="{gy + 3:.1f}" width="4" height="4" fill="#1d1236"/>')
        bar.append(
            f'<text x="{gx + 16:.1f}" y="{bar_y + bar_h / 2 + size * 0.36:.1f}" font-size="{size}" '
            f'fill="{TEXT}" font-weight="600">{escape(t)}</text>'
        )
        if i < len(focus) - 1:
            bar.append(
                f'<rect x="{x + w - 1:.1f}" y="{bar_y + 9}" width="1.5" height="{bar_h - 18}" fill="{BORDER}" opacity="0.5"/>'
            )
        x += w

    stack = chip_row(["TypeScript", "Python", "Next.js", "FastAPI", "LangGraph", "Claude"],
                     W / 2, 226, gap=8, size=11, upper=False, color=TEXT)

    def back_h(t):  # tall at the edges, low in the middle
        d = abs(t - 0.5) * 2
        return 22 + 80 * d ** 1.6

    def front_h(t):
        d = abs(t - 0.5) * 2
        return 12 + 62 * d ** 2.2

    clouds = (
        f'<g>{pixel_cloud(90, 70, 6, "#7b55b3", 0.35)}'
        f'<animateTransform attributeName="transform" type="translate" values="0 0;40 0;0 0" dur="40s" repeatCount="indefinite"/></g>'
        f'<g>{pixel_cloud(640, 40, 5, "#7b55b3", 0.3)}'
        f'<animateTransform attributeName="transform" type="translate" values="0 0;-30 0;0 0" dur="34s" repeatCount="indefinite"/></g>'
        f'<g>{pixel_cloud(760, 118, 4, "#9a6fd0", 0.25)}'
        f'<animateTransform attributeName="transform" type="translate" values="0 0;25 0;0 0" dur="28s" repeatCount="indefinite"/></g>'
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}" shape-rendering="crispEdges" role="img" aria-label="Amaan Fysal, AI Engineer in London">
<title>Amaan Fysal - AI Engineer - London</title>
<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{SKY_TOP}"/><stop offset="0.6" stop-color="{SKY_MID}"/><stop offset="1" stop-color="{SKY_LOW}"/>
  </linearGradient>
  <radialGradient id="haze" cx="0.5" cy="1" r="0.7">
    <stop offset="0" stop-color="#d946ef" stop-opacity="0.35"/><stop offset="1" stop-color="#d946ef" stop-opacity="0"/>
  </radialGradient>
  <filter id="glow" x="-20%" y="-50%" width="140%" height="200%">
    <feGaussianBlur stdDeviation="4" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <clipPath id="frame"><rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="14"/></clipPath>
</defs>
<g clip-path="url(#frame)">
  <rect width="{W}" height="{H}" fill="url(#sky)"/>
  <rect width="{W}" height="{H}" fill="url(#haze)"/>
  {stars(rng, W, 200, 90)}
  {moon(880, 72, 34)}
  {clouds}
  {skyline(rng, -10, W + 10, H, back_h, "#2c1850", ["#8b5cf6", "#a78bfa"], 0.18)}
  {skyline(rng, -10, W + 10, H, front_h, "#170d2b", ["#f0abfc", "#fde68a", "#c4b5fd"], 0.22)}
  <rect x="0" y="{H - 4}" width="{W}" height="4" fill="#0f0820"/>
</g>
<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="14" fill="none" stroke="{BORDER}" stroke-width="2"/>
<rect x="10" y="10" width="{W - 20}" height="{H - 20}" rx="9" fill="none" stroke="{BORDER}" stroke-opacity="0.25"/>
{pixel_frame(W, H, 14, BORDER)}

<text x="{W / 2 - 160}" y="62" font-size="14" fill="{SOFT}" opacity="0.9">&gt; hello_world();<tspan fill="{ACCENT}"><animate attributeName="opacity" values="1;1;0;0" dur="1.1s" repeatCount="indefinite"/>_</tspan></text>
<g filter="url(#glow)" text-anchor="middle" font-weight="800" font-size="50" letter-spacing="3">
  <text x="{W / 2}" y="118"><tspan fill="{TEXT}">AMAAN </tspan><tspan fill="{ACCENT}">FYSAL</tspan></text>
</g>
<g font-size="12.5" fill="{SOFT}" letter-spacing="4" text-anchor="middle">
  <rect x="{W / 2 - 250}" y="144" width="70" height="2" fill="{BORDER}" opacity="0.6"/>
  <rect x="{W / 2 + 180}" y="144" width="70" height="2" fill="{BORDER}" opacity="0.6"/>
  <text x="{W / 2}" y="150">AI ENGINEER · LONDON, UK</text>
</g>
{"".join(bar)}
{stack}
</svg>
"""


# ---------------------------------------------------------------- cards

def icon_house(cx, cy):
    c = "#e9d5ff"
    d = "#a78bfa"
    w = "#fde68a"
    return f"""
<g shape-rendering="crispEdges">
  <rect x="{cx - 54}" y="{cy - 6}" width="108" height="56" fill="#2c1850" stroke="{c}" stroke-width="3"/>
  <polygon points="{cx - 66},{cy - 4} {cx},{cy - 46} {cx + 66},{cy - 4}" fill="#3b2066" stroke="{c}" stroke-width="3" stroke-linejoin="miter"/>
  <rect x="{cx - 40}" y="{cy + 6}" width="16" height="14" fill="{w}"><animate attributeName="opacity" values="1;0.3;1" dur="5s" repeatCount="indefinite"/></rect>
  <rect x="{cx - 8}" y="{cy + 6}" width="16" height="14" fill="{d}"/>
  <rect x="{cx + 24}" y="{cy + 6}" width="16" height="14" fill="{w}"/>
  <rect x="{cx - 9}" y="{cy + 28}" width="18" height="22" fill="{c}"/>
  <rect x="{cx - 4}" y="{cy - 28}" width="8" height="8" fill="{w}"/>
  <rect x="{cx + 34}" y="{cy - 44}" width="10" height="20" fill="#3b2066" stroke="{c}" stroke-width="3"/>
</g>"""


def icon_doc_search(cx, cy):
    c = "#e9d5ff"
    return f"""
<g>
  <rect x="{cx - 46}" y="{cy - 44}" width="76" height="92" fill="#2c1850" stroke="{c}" stroke-width="3"/>
  <rect x="{cx - 34}" y="{cy - 30}" width="40" height="5" fill="#a78bfa"/>
  <rect x="{cx - 34}" y="{cy - 18}" width="52" height="5" fill="#7c5bbf"/>
  <rect x="{cx - 34}" y="{cy - 6}" width="46" height="5" fill="#7c5bbf"/>
  <rect x="{cx - 34}" y="{cy + 6}" width="30" height="5" fill="#f0abfc"/>
  <rect x="{cx - 34}" y="{cy + 18}" width="40" height="5" fill="#7c5bbf"/>
  <circle cx="{cx + 28}" cy="{cy + 16}" r="22" fill="#1d1236" fill-opacity="0.7" stroke="{c}" stroke-width="5"/>
  <rect x="{cx + 42}" y="{cy + 32}" width="10" height="26" fill="{c}" transform="rotate(-45 {cx + 47} {cy + 45})"/>
  <text x="{cx + 28}" y="{cy + 22}" text-anchor="middle" font-size="16" font-weight="800" fill="#fde68a">[1]</text>
</g>"""


def icon_graph(cx, cy):
    c = "#e9d5ff"
    nodes = {
        "p": (cx - 70, cy),
        "a": (cx - 10, cy - 34),
        "g": (cx - 10, cy),
        "o": (cx - 10, cy + 34),
        "w": (cx + 46, cy),
        "j": (cx + 92, cy),
    }
    edges = [("p", "a"), ("p", "g"), ("p", "o"), ("a", "w"), ("g", "w"), ("o", "w"), ("w", "j")]
    out = ['<g>']
    for a, b in edges:
        (x1, y1), (x2, y2) = nodes[a], nodes[b]
        out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#a78bfa" stroke-width="3"/>')
    # a packet moving along the pipeline
    out.append(
        f'<rect width="8" height="8" fill="#fde68a"><animateMotion dur="3.5s" repeatCount="indefinite" '
        f'path="M{nodes["p"][0] - 4},{nodes["p"][1] - 4} L{nodes["g"][0] - 4},{nodes["g"][1] - 4} '
        f'L{nodes["w"][0] - 4},{nodes["w"][1] - 4} L{nodes["j"][0] - 4},{nodes["j"][1] - 4}"/></rect>'
    )
    colors = {"p": "#c084fc", "a": "#a5b4fc", "g": "#a5b4fc", "o": "#a5b4fc", "w": "#f0abfc", "j": "#fde68a"}
    for k, (x, y) in nodes.items():
        out.append(f'<rect x="{x - 11}" y="{y - 11}" width="22" height="22" fill="#2c1850" stroke="{colors[k]}" stroke-width="3"/>')
        out.append(f'<text x="{x}" y="{y + 4.5}" text-anchor="middle" font-size="12" font-weight="800" fill="{c}">{k.upper()}</text>')
    out.append("</g>")
    return "".join(out)


def icon_browser(cx, cy):
    c = "#e9d5ff"
    return f"""
<g>
  <rect x="{cx - 80}" y="{cy - 46}" width="160" height="96" fill="#2c1850" stroke="{c}" stroke-width="3"/>
  <rect x="{cx - 80}" y="{cy - 46}" width="160" height="16" fill="#3b2066" stroke="{c}" stroke-width="3"/>
  <rect x="{cx - 72}" y="{cy - 41}" width="6" height="6" fill="#fda4af"/>
  <rect x="{cx - 62}" y="{cy - 41}" width="6" height="6" fill="#fde68a"/>
  <rect x="{cx - 52}" y="{cy - 41}" width="6" height="6" fill="#86efac"/>
  <rect x="{cx - 66}" y="{cy - 20}" width="90" height="10" fill="#1d1236" stroke="#7c5bbf" stroke-width="2"/>
  <rect x="{cx + 28}" y="{cy - 20}" width="24" height="10" fill="#c084fc"/>
  <rect x="{cx - 66}" y="{cy}" width="54" height="6" fill="#a78bfa"/>
  <rect x="{cx - 66}" y="{cy + 12}" width="40" height="6" fill="#7c5bbf"/>
  <rect x="{cx - 66}" y="{cy + 26}" width="54" height="6" fill="#a78bfa"/>
  <rect x="{cx - 66}" y="{cy + 38}" width="34" height="6" fill="#7c5bbf"/>
  <text x="{cx + 30}" y="{cy + 14}" font-size="14" font-weight="800" fill="#86efac">✓</text>
  <text x="{cx + 30}" y="{cy + 40}" font-size="14" font-weight="800" fill="#86efac">✓</text>
  <g>
    <polygon points="0,0 0,18 5,13 9,21 12,20 8,12 14,12" fill="#fde68a" stroke="#1d1236" stroke-width="1.5"/>
    <animateTransform attributeName="transform" type="translate"
      values="{cx + 6},{cy - 2}; {cx + 40},{cy - 18}; {cx + 18},{cy + 24}; {cx + 6},{cy - 2}" dur="5s" repeatCount="indefinite"/>
  </g>
</g>"""


CARDS = [
    {
        "slug": "virtual-care-home",
        "num": "01",
        "title": "Virtual Care Home",
        "kind": "TypeScript · Simulation",
        "desc": [
            "A simulated UK care home that generates",
            "fully labelled activity data for ML models.",
        ],
        "tags": ["TypeScript", "Seeded sim", "Pixel art"],
        "icon": icon_house,
        "seed": 11,
    },
    {
        "slug": "guide-search-rag",
        "num": "02",
        "title": "GuideSearch",
        "kind": "Python · Evaluated RAG",
        "desc": [
            "Cited answers over UK infection control",
            "guidance, measured on a 50-question set.",
        ],
        "tags": ["Hybrid search", "Re-rank", "Evals"],
        "icon": icon_doc_search,
        "seed": 12,
    },
    {
        "slug": "risk-crew-agents",
        "num": "03",
        "title": "RiskCrew",
        "kind": "Python · Multi-agent",
        "desc": [
            "Fault-tolerant LangGraph pipeline for a",
            "weekly care home air quality report.",
        ],
        "tags": ["LangGraph", "Claude", "Fault injection"],
        "icon": icon_graph,
        "seed": 13,
    },
    {
        "slug": "care-scout-browseragent",
        "num": "04",
        "title": "CareScout",
        "kind": "Python · Browser agent",
        "desc": [
            "Goal-driven agent that finds care homes on",
            "the CQC site, graded against the CQC API.",
        ],
        "tags": ["Playwright", "Claude", "Eval harness"],
        "icon": icon_browser,
        "seed": 14,
    },
]


def card(c: dict) -> str:
    W, H, ART = 460, 360, 176
    rng = random.Random(c["seed"])
    tags = []
    x = 22
    for t in c["tags"]:
        svg, w = chip(x, 286, t, size=10, pad=8, h=19)
        tags.append(svg)
        x += w + 7
    desc = "".join(
        f'<text x="22" y="{252 + i * 19}" font-size="13" fill="{MUTED}">{escape(line)}</text>'
        for i, line in enumerate(c["desc"])
    )

    def sky_h(t):
        d = abs(t - 0.5) * 2
        return 14 + 46 * d ** 1.5

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}" role="img" aria-label="Project {c["num"]}: {escape(c["title"])}">
<title>{escape(c["title"])}</title>
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#1e1336"/><stop offset="1" stop-color="#120a22"/>
  </linearGradient>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{SKY_TOP}"/><stop offset="1" stop-color="#3a1b62"/>
  </linearGradient>
  <clipPath id="card"><rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="14"/></clipPath>
</defs>
<g clip-path="url(#card)">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <rect width="{W}" height="{ART}" fill="url(#sky)"/>
  <g shape-rendering="crispEdges">
    {stars(rng, W, ART - 40, 34)}
    {skyline(rng, -6, W + 6, ART, sky_h, "#22133f", ["#8b5cf6", "#f0abfc", "#fde68a"], 0.16)}
  </g>
  {moon(414, 44, 16)}
  {c["icon"](W // 2, 96)}
  <rect x="0" y="{ART}" width="{W}" height="2" fill="{BORDER}" opacity="0.5"/>
</g>
<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="14" fill="none" stroke="{BORDER}" stroke-opacity="0.75" stroke-width="2"/>
<rect x="16" y="16" width="{text_w("PROJECT / " + c["num"], 10) + 16:.1f}" height="20" rx="5" fill="#1d1236" fill-opacity="0.85" stroke="{BORDER}" stroke-opacity="0.7"/>
<text x="24" y="30" font-size="10" fill="{SOFT}" font-weight="700" letter-spacing="0.5">PROJECT / {c["num"]}</text>

<text x="22" y="210" font-size="20" font-weight="800" fill="{TEXT}">{escape(c["title"])}</text>
<text x="22" y="229" font-size="10.5" font-weight="700" fill="{ACCENT}" letter-spacing="1.2">{escape(c["kind"].upper())}</text>
{desc}
{"".join(tags)}
<rect x="22" y="320" width="150" height="26" rx="7" fill="#8b5cf6"/>
<text x="97" y="337.5" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">View repository ↗</text>
<g transform="translate({W - 62},320)" fill="none" stroke="{SOFT}" stroke-width="1.5">
  <rect x="0" y="0" width="26" height="26" rx="13"/>
  <text x="13" y="17" text-anchor="middle" font-size="10" fill="{SOFT}" stroke="none" font-weight="700">&lt;/&gt;</text>
</g>
<g transform="translate({W - 32},320)" fill="none" stroke="{SOFT}" stroke-width="1.5">
  <rect x="0" y="0" width="26" height="26" rx="6"/>
  <path d="M9 17 L17 9 M11 9 H17 V15"/>
</g>
</svg>
"""


def main() -> None:
    (ASSETS / "cards").mkdir(parents=True, exist_ok=True)
    (ASSETS / "banner.svg").write_text(banner())
    for c in CARDS:
        (ASSETS / "cards" / f"{c['slug']}.svg").write_text(card(c))
    print("wrote", ASSETS)


if __name__ == "__main__":
    main()

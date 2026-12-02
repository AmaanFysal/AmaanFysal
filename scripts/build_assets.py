"""Generate the project card SVGs used by README.md.

Run: python3 scripts/build_assets.py
Writes assets/cards/*.svg. Output is deterministic.

Style: old engraving / notebook page. Parchment, ink and sepia, taken from
the opening frames of the hero animation (assets/hero.webp).
"""

from __future__ import annotations

import math
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

SERIF = "Didot,'Bodoni 72','Baskerville','Libre Baskerville',Georgia,'Times New Roman',serif"
MONO = "'SFMono-Regular',Menlo,Consolas,'Liberation Mono',monospace"
CHAR_W = 0.62  # approx monospace advance as a fraction of font size

PAPER_TOP = "#f4ead3"
PAPER_LOW = "#e7d6b0"
INK = "#231b12"
SEPIA = "#8a6a42"
SEPIA_SOFT = "#b89a6c"
RUST = "#9c3d22"
MUTED = "#4a3d2c"


def text_w(s: str, size: float) -> float:
    return len(s) * size * CHAR_W


def chip(x: float, y: float, label: str, size: float = 9.5, pad: float = 8, h: float = 19) -> tuple[str, float]:
    label = label.upper()
    w = text_w(label, size) + pad * 2
    svg = (
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="2" fill="none" stroke="{SEPIA}"/>'
        f'<text x="{x + w / 2:.1f}" y="{y + h / 2 + size * 0.36:.1f}" text-anchor="middle" font-family="{MONO}" '
        f'font-size="{size}" fill="{SEPIA}" font-weight="600" letter-spacing="0.6">{escape(label)}</text>'
    )
    return svg, w


def clock_face(cx: float, cy: float, r: float) -> str:
    """A small engraved clock face with roman numerals, hands slowly turning."""
    numerals = ["XII", "I", "II", "III", "IIII", "V", "VI", "VII", "VIII", "IX", "X", "XI"]
    out = [
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="1.4"/>',
        f'<circle cx="{cx}" cy="{cy}" r="{r - 4}" fill="none" stroke="{INK}" stroke-width="0.6"/>',
    ]
    for i in range(60):
        a = math.radians(i * 6 - 90)
        r1 = r - 4
        r2 = r - (8 if i % 5 == 0 else 6)
        out.append(
            f'<line x1="{cx + r1 * math.cos(a):.1f}" y1="{cy + r1 * math.sin(a):.1f}" '
            f'x2="{cx + r2 * math.cos(a):.1f}" y2="{cy + r2 * math.sin(a):.1f}" stroke="{INK}" '
            f'stroke-width="{1 if i % 5 == 0 else 0.5}"/>'
        )
    # Only the quarter hours get numerals; twelve would overlap at this size.
    for i, n in enumerate(numerals):
        if i % 3:
            continue
        a = math.radians(i * 30 - 90)
        rr = r - 14
        out.append(
            f'<text x="{cx + rr * math.cos(a):.1f}" y="{cy + rr * math.sin(a):.1f}" text-anchor="middle" '
            f'dominant-baseline="central" font-family="{SERIF}" font-size="7.5" fill="{INK}">{n}</text>'
        )
    out.append(
        f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - r * 0.45}" stroke="{INK}" stroke-width="1.8">'
        f'<animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="120s" repeatCount="indefinite"/></line>'
        f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - r * 0.68}" stroke="{INK}" stroke-width="1">'
        f'<animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="10s" repeatCount="indefinite"/></line>'
        f'<circle cx="{cx}" cy="{cy}" r="2" fill="{RUST}"/>'
    )
    return "".join(out)


def notebook_marks(w: int, h: int) -> str:
    """Faint construction lines, like a da Vinci notebook page."""
    out = []
    for x in range(0, w, 20):
        out.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{h}" stroke="{SEPIA}" stroke-width="0.4" opacity="0.18"/>')
    for y in range(0, h, 20):
        out.append(f'<line x1="0" y1="{y}" x2="{w}" y2="{y}" stroke="{SEPIA}" stroke-width="0.4" opacity="0.18"/>')
    cx, cy = w / 2, h / 2 + 6
    for r in (62, 78):
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{SEPIA}" stroke-width="0.6" opacity="0.45" stroke-dasharray="2 3"/>')
    for i in range(16):
        a = math.radians(i * 22.5)
        out.append(
            f'<line x1="{cx + 82 * math.cos(a):.1f}" y1="{cy + 82 * math.sin(a):.1f}" '
            f'x2="{cx + 96 * math.cos(a):.1f}" y2="{cy + 96 * math.sin(a):.1f}" stroke="{SEPIA}" stroke-width="0.6" opacity="0.45"/>'
        )
    return "".join(out)


# ---------------------------------------------------------------- icons (ink line drawings)

def g_ink(body: str) -> str:
    return (
        f'<g fill="none" stroke="{INK}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">{body}</g>'
    )


def icon_house(cx, cy):
    hatch = "".join(
        f'<line x1="{cx - 50 + i * 6}" y1="{cy - 4}" x2="{cx - 56 + i * 6}" y2="{cy + 2}" stroke-width="0.7"/>'
        for i in range(1, 18)
    )
    return g_ink(
        f'<rect x="{cx - 54}" y="{cy - 6}" width="108" height="58" fill="{PAPER_TOP}"/>'
        f'<polygon points="{cx - 66},{cy - 4} {cx},{cy - 48} {cx + 66},{cy - 4}" fill="{PAPER_TOP}"/>'
        f'{hatch}'
        f'<rect x="{cx - 40}" y="{cy + 8}" width="16" height="14"/><line x1="{cx - 32}" y1="{cy + 8}" x2="{cx - 32}" y2="{cy + 22}" stroke-width="1"/>'
        f'<rect x="{cx + 24}" y="{cy + 8}" width="16" height="14"/><line x1="{cx + 32}" y1="{cy + 8}" x2="{cx + 32}" y2="{cy + 22}" stroke-width="1"/>'
        f'<rect x="{cx - 9}" y="{cy + 26}" width="18" height="26"/>'
        f'<circle cx="{cx}" cy="{cy - 24}" r="7"/>'
        f'<rect x="{cx + 34}" y="{cy - 46}" width="10" height="22" fill="{PAPER_TOP}"/>'
        f'<circle cx="{cx + 5}" cy="{cy + 40}" r="1.2" fill="{INK}"/>'
    ) + f'<rect x="{cx - 8}" y="{cy + 10}" width="16" height="10" fill="{RUST}" opacity="0.85"><animate attributeName="opacity" values="0.85;0.2;0.85" dur="5s" repeatCount="indefinite"/></rect>'


def icon_doc_search(cx, cy):
    lines = "".join(
        f'<line x1="{cx - 34}" y1="{cy - 26 + i * 11}" x2="{cx - 34 + L}" y2="{cy - 26 + i * 11}" stroke-width="1.4"/>'
        for i, L in enumerate([40, 52, 46, 30, 42, 36])
    )
    return g_ink(
        f'<path d="M{cx - 46} {cy - 44} H{cx + 18} L{cx + 30} {cy - 32} V{cy + 48} H{cx - 46} Z" fill="{PAPER_TOP}"/>'
        f'<path d="M{cx + 18} {cy - 44} V{cy - 32} H{cx + 30}" stroke-width="1.4"/>'
        f'{lines}'
        f'<circle cx="{cx + 30}" cy="{cy + 14}" r="22" fill="{PAPER_TOP}" stroke-width="3"/>'
        f'<line x1="{cx + 46}" y1="{cy + 30}" x2="{cx + 64}" y2="{cy + 48}" stroke-width="6"/>'
    ) + (
        f'<text x="{cx + 30}" y="{cy + 20}" text-anchor="middle" font-family="{SERIF}" font-size="17" '
        f'font-weight="700" fill="{RUST}">[1]</text>'
    )


def icon_graph(cx, cy):
    nodes = {
        "P": (cx - 74, cy),
        "A": (cx - 14, cy - 36),
        "G": (cx - 14, cy),
        "O": (cx - 14, cy + 36),
        "W": (cx + 44, cy),
        "J": (cx + 94, cy),
    }
    edges = [("P", "A"), ("P", "G"), ("P", "O"), ("A", "W"), ("G", "W"), ("O", "W"), ("W", "J")]
    body = []
    for a, b in edges:
        (x1, y1), (x2, y2) = nodes[a], nodes[b]
        body.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke-width="1.4"/>')
    for k, (x, y) in nodes.items():
        body.append(f'<circle cx="{x}" cy="{y}" r="12" fill="{PAPER_TOP}"/>')
    out = g_ink("".join(body))
    for k, (x, y) in nodes.items():
        color = RUST if k == "J" else INK
        out += (
            f'<text x="{x}" y="{y + 4.5}" text-anchor="middle" font-family="{SERIF}" font-size="13" '
            f'font-weight="700" fill="{color}">{k}</text>'
        )
    p, g, w, j = nodes["P"], nodes["G"], nodes["W"], nodes["J"]
    out += (
        f'<circle r="3.5" fill="{RUST}"><animateMotion dur="3.5s" repeatCount="indefinite" '
        f'path="M{p[0] + 12},{p[1]} L{g[0] - 12},{g[1]} M{g[0] + 12},{g[1]} L{w[0] - 12},{w[1]} M{w[0] + 12},{w[1]} L{j[0] - 12},{j[1]}"/></circle>'
    )
    return out


def icon_browser(cx, cy):
    rows = "".join(
        f'<line x1="{cx - 66}" y1="{cy + 2 + i * 12}" x2="{cx - 66 + L}" y2="{cy + 2 + i * 12}" stroke-width="1.4"/>'
        for i, L in enumerate([54, 40, 54, 34])
    )
    return g_ink(
        f'<rect x="{cx - 80}" y="{cy - 46}" width="160" height="96" fill="{PAPER_TOP}"/>'
        f'<line x1="{cx - 80}" y1="{cy - 30}" x2="{cx + 80}" y2="{cy - 30}"/>'
        f'<circle cx="{cx - 70}" cy="{cy - 38}" r="2.5" stroke-width="1.2"/>'
        f'<circle cx="{cx - 62}" cy="{cy - 38}" r="2.5" stroke-width="1.2"/>'
        f'<circle cx="{cx - 54}" cy="{cy - 38}" r="2.5" stroke-width="1.2"/>'
        f'<rect x="{cx - 66}" y="{cy - 22}" width="90" height="12" stroke-width="1.4"/>'
        f'<rect x="{cx + 28}" y="{cy - 22}" width="26" height="12" stroke-width="1.4"/>'
        f'{rows}'
        f'<path d="M{cx + 28} {cy + 8} l4 4 l8 -9" stroke="{RUST}"/>'
        f'<path d="M{cx + 28} {cy + 32} l4 4 l8 -9" stroke="{RUST}"/>'
    ) + (
        f'<g><path d="M0 0 V18 L5 13 L9 21 L12 20 L8 12 H14 Z" fill="{PAPER_TOP}" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/>'
        f'<animateTransform attributeName="transform" type="translate" '
        f'values="{cx + 6},{cy - 2}; {cx + 40},{cy - 18}; {cx + 18},{cy + 24}; {cx + 6},{cy - 2}" dur="5s" repeatCount="indefinite"/></g>'
    )


CARDS = [
    {
        "slug": "virtual-care-home",
        "num": "IIII",
        "title": "Virtual Care Home",
        "kind": "TypeScript · Simulation",
        "desc": [
            "A simulated UK care home that generates",
            "fully labelled activity data for ML models.",
        ],
        "tags": ["TypeScript", "Seeded sim", "Pixel art"],
        "icon": icon_house,
    },
    {
        "slug": "guide-search-rag",
        "num": "I",
        "title": "GuideSearch",
        "kind": "Python · Evaluated RAG",
        "desc": [
            "Cited answers over UK infection control",
            "guidance, measured on a 50-question set.",
        ],
        "tags": ["Hybrid search", "Re-rank", "Evals"],
        "icon": icon_doc_search,
    },
    {
        "slug": "risk-crew-agents",
        "num": "II",
        "title": "RiskCrew",
        "kind": "Python · Multi-agent",
        "desc": [
            "Fault-tolerant LangGraph pipeline for a",
            "weekly care home air quality report.",
        ],
        "tags": ["LangGraph", "Claude", "Fault injection"],
        "icon": icon_graph,
    },
    {
        "slug": "care-scout-browseragent",
        "num": "III",
        "title": "CareScout",
        "kind": "Python · Browser agent",
        "desc": [
            "Goal-driven agent that finds care homes on",
            "the CQC site, graded against the CQC API.",
        ],
        "tags": ["Playwright", "Claude", "Eval harness"],
        "icon": icon_browser,
    },
]


def card(c: dict) -> str:
    W, H, ART = 460, 360, 176
    tags = []
    x = 24
    for t in c["tags"]:
        svg, w = chip(x, 286, t)
        tags.append(svg)
        x += w + 7
    desc = "".join(
        f'<text x="24" y="{254 + i * 18}" font-family="{SERIF}" font-size="14" fill="{MUTED}">{escape(line)}</text>'
        for i, line in enumerate(c["desc"])
    )
    plate = f"PLATE {c['num']}"
    plate_w = len(plate) * 6.6 + 18

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Project: {escape(c["title"])}">
<title>{escape(c["title"])}</title>
<defs>
  <linearGradient id="paper" x1="0" y1="0" x2="0.3" y2="1">
    <stop offset="0" stop-color="{PAPER_TOP}"/><stop offset="1" stop-color="{PAPER_LOW}"/>
  </linearGradient>
  <radialGradient id="age" cx="0.5" cy="0.45" r="0.75">
    <stop offset="0.6" stop-color="#7a5a32" stop-opacity="0"/><stop offset="1" stop-color="#7a5a32" stop-opacity="0.28"/>
  </radialGradient>
  <clipPath id="card"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="6"/></clipPath>
</defs>
<g clip-path="url(#card)">
  <rect width="{W}" height="{H}" fill="url(#paper)"/>
  <g>{notebook_marks(W, ART)}</g>
  {clock_face(410, 48, 30)}
  {c["icon"](W // 2, 98)}
  <line x1="18" y1="{ART}" x2="{W - 18}" y2="{ART}" stroke="{INK}" stroke-width="1"/>
  <line x1="18" y1="{ART + 3}" x2="{W - 18}" y2="{ART + 3}" stroke="{INK}" stroke-width="0.5"/>
  <rect width="{W}" height="{H}" fill="url(#age)"/>
</g>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="6" fill="none" stroke="{INK}" stroke-width="1.5"/>
<rect x="7" y="7" width="{W - 14}" height="{H - 14}" rx="3" fill="none" stroke="{SEPIA}" stroke-width="0.7"/>
<rect x="18" y="18" width="{plate_w:.1f}" height="20" fill="{PAPER_TOP}" stroke="{INK}"/>
<text x="{18 + plate_w / 2:.1f}" y="32" text-anchor="middle" font-family="{SERIF}" font-size="11" fill="{INK}" letter-spacing="1.5">{plate}</text>

<text x="24" y="212" font-family="{SERIF}" font-size="24" font-weight="700" fill="{INK}">{escape(c["title"])}</text>
<text x="24" y="232" font-family="{MONO}" font-size="10" font-weight="600" fill="{RUST}" letter-spacing="1.4">{escape(c["kind"].upper())}</text>
{desc}
{"".join(tags)}
<rect x="24" y="320" width="150" height="26" rx="2" fill="{INK}"/>
<text x="99" y="337.5" text-anchor="middle" font-family="{SERIF}" font-size="13" fill="{PAPER_TOP}" letter-spacing="0.5">View repository ↗</text>
<text x="{W - 24}" y="338" text-anchor="end" font-family="{SERIF}" font-style="italic" font-size="12" fill="{SEPIA}">github.com/AmaanFysal</text>
</svg>
"""


def main() -> None:
    (ASSETS / "cards").mkdir(parents=True, exist_ok=True)
    for c in CARDS:
        (ASSETS / "cards" / f"{c['slug']}.svg").write_text(card(c))
    print("wrote", ASSETS / "cards")


if __name__ == "__main__":
    main()

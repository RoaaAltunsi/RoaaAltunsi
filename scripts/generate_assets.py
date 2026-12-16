"""Generate the profile README SVGs (light + dark) into <repo>/assets.

Usage: python scripts/generate_assets.py .
"""
import math
import sys
from pathlib import Path

OUT = Path(sys.argv[1]) / "assets"
OUT.mkdir(parents=True, exist_ok=True)

SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', 'Cascadia Code', SFMono-Regular, Consolas, monospace"

THEMES = {
    "dark": dict(
        bg1="#0B0F1A", bg2="#131A2B", border="#263041", text="#E6EDF3", muted="#8B949E",
        a1="#8B5CF6", a2="#22D3EE", node="#161E30", grid="#1C2436", card="#0F1524",
    ),
    "light": dict(
        bg1="#FFFFFF", bg2="#EEF2FF", border="#D8DEE9", text="#0F172A", muted="#526070",
        a1="#6D28D9", a2="#0891B2", node="#FFFFFF", grid="#E3E8F4", card="#FFFFFF",
    ),
}

ROLES = ["Full-Stack Software Engineer", "Agentic AI Engineer", "Frontend Engineer"]


def banner(t):
    w, h = 1200, 320
    cx, cy, r = 965, 160, 112
    sats = ["LLMs", "RAG", "Tools", "Data", "Sandbox", "UI"]

    lines, nodes = [], []
    for i, label in enumerate(sats):
        ang = math.radians(-90 + i * 60)
        x, y = cx + r * math.cos(ang), cy + r * math.sin(ang)
        lines.append(
            f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" class="edge"/>'
            f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" class="pulse" '
            f'style="animation-delay:{i * 0.45:.2f}s"/>'
        )
        nodes.append(
            f'<g class="sat" style="animation-delay:{i * 0.45:.2f}s">'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="27" fill="{t["node"]}" stroke="url(#acc)" stroke-width="1.6"/>'
            f'<text x="{x:.1f}" y="{y + 4:.1f}" class="nl">{label}</text></g>'
        )

    roles = "".join(
        f'<text x="64" y="186" class="role" style="animation-delay:{i * 3}s">{role}</text>'
        for i, role in enumerate(ROLES)
    )

    # dotted grid behind the graph
    dots = "".join(
        f'<circle cx="{x}" cy="{y}" r="1.2" fill="{t["grid"]}"/>'
        for x in range(780, 1170, 26) for y in range(20, 310, 26)
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Roaa Altunsi, Full-Stack Software Engineer and Agentic AI Engineer">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["bg1"]}"/><stop offset="1" stop-color="{t["bg2"]}"/></linearGradient>
  <linearGradient id="acc" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t["a1"]}"/><stop offset="1" stop-color="{t["a2"]}"/></linearGradient>
  <radialGradient id="glow"><stop offset="0" stop-color="{t["a1"]}" stop-opacity=".35"/><stop offset="1" stop-color="{t["a1"]}" stop-opacity="0"/></radialGradient>
  <clipPath id="clip"><rect width="{w}" height="{h}" rx="18"/></clipPath>
</defs>
<style>
  .name {{ font: 700 60px {SANS}; fill: {t["text"]}; letter-spacing: -1px; }}
  .cmd  {{ font: 500 16px {MONO}; fill: {t["muted"]}; }}
  .cur  {{ fill: {t["a2"]}; animation: blink 1.1s steps(1) infinite; }}
  .role {{ font: 600 30px {SANS}; fill: url(#acc); opacity: 0; animation: role 9s infinite; }}
  .sub  {{ font: 400 17px {SANS}; fill: {t["muted"]}; }}
  .loc  {{ font: 500 15px {SANS}; fill: {t["text"]}; }}
  .nl   {{ font: 600 11px {SANS}; fill: {t["text"]}; text-anchor: middle; }}
  .core {{ font: 700 13px {MONO}; fill: #FFFFFF; text-anchor: middle; }}
  .edge {{ stroke: {t["border"]}; stroke-width: 1.5; }}
  .pulse {{ stroke: url(#acc); stroke-width: 2.5; stroke-linecap: round; stroke-dasharray: 10 130; stroke-dashoffset: 140; animation: flow 2.7s linear infinite; }}
  .sat  {{ animation: pop 2.7s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
  .ring {{ fill: none; stroke: url(#acc); stroke-width: 1.5; transform-origin: {cx}px {cy}px; animation: ring 3s ease-out infinite; }}
  @keyframes blink {{ 50% {{ opacity: 0; }} }}
  @keyframes role {{
    0%   {{ opacity: 0; transform: translateY(14px); }}
    5%, 30% {{ opacity: 1; transform: translateY(0); }}
    35%, 100% {{ opacity: 0; transform: translateY(-14px); }}
  }}
  @keyframes flow {{ to {{ stroke-dashoffset: 0; }} }}
  @keyframes pop {{ 0%, 70%, 100% {{ transform: scale(1); }} 80% {{ transform: scale(1.09); }} }}
  @keyframes ring {{ 0% {{ transform: scale(.6); opacity: .9; }} 100% {{ transform: scale(1.5); opacity: 0; }} }}
  @media (prefers-reduced-motion: reduce) {{
    .role, .pulse, .sat, .ring, .cur {{ animation: none; }}
    .role:first-of-type {{ opacity: 1; }}
  }}
</style>
<g clip-path="url(#clip)">
  <rect width="{w}" height="{h}" fill="url(#bg)"/>
  {dots}
  <circle cx="{cx}" cy="{cy}" r="150" fill="url(#glow)"/>
  <rect x="0" y="0" width="6" height="{h}" fill="url(#acc)"/>
</g>
<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="18" fill="none" stroke="{t["border"]}"/>

<text x="64" y="76" class="cmd">~/roaa $ whoami<tspan class="cur"> ▍</tspan></text>
<text x="62" y="140" class="name">Roaa Altunsi</text>
{roles}
<text x="64" y="230" class="sub">I build production SaaS platforms and AI agents, from UI to database.</text>
<g transform="translate(64 262)">
  <path d="M7 0C3.1 0 0 3.1 0 7c0 5.2 7 12 7 12s7-6.8 7-12c0-3.9-3.1-7-7-7zm0 9.6A2.6 2.6 0 1 1 7 4.4a2.6 2.6 0 0 1 0 5.2z" fill="url(#acc)"/>
  <text x="24" y="14" class="loc">Jeddah, Saudi Arabia  ·  Open to Riyadh / Remote</text>
</g>

{"".join(lines)}
<circle cx="{cx}" cy="{cy}" r="36" class="ring"/>
<circle cx="{cx}" cy="{cy}" r="36" fill="url(#acc)"/>
<text x="{cx}" y="{cy + 5}" class="core">agent</text>
{"".join(nodes)}
</svg>
'''


STATS = [
    ("75%", "lower LLM token", "and cost"),
    ("12", "third-party", "integrations shipped"),
    ("2+", "years building", "production software"),
    ("4.98", "GPA out of 5", "First-Class Honors"),
    ("1st", "place at the", "DTEDUHACK Hackathon"),
]


def stats(t):
    cw, gap, h = 224, 20, 168
    w = cw * len(STATS) + gap * (len(STATS) - 1)
    cards = []
    for i, (num, l1, l2) in enumerate(STATS):
        x = i * (cw + gap)
        mid = x + cw / 2
        cards.append(f'''<g>
  <rect x="{x + .5}" y=".5" width="{cw - 1}" height="{h - 1}" rx="16" fill="{t["card"]}" stroke="{t["border"]}"/>
  <rect x="{x + 24}" y="0" width="{cw - 48}" height="3" rx="1.5" fill="url(#acc)"/>
  <text x="{mid}" y="80" class="num">{num}</text>
  <text x="{mid}" y="114" class="lbl">{l1}</text>
  <text x="{mid}" y="134" class="lbl">{l2}</text>
</g>''')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Impact: 75% lower LLM cost, 12 integrations, 2+ years, GPA 4.98 of 5, 1st place hackathon">
<defs><linearGradient id="acc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["a1"]}"/><stop offset="1" stop-color="{t["a2"]}"/></linearGradient></defs>
<style>
  .num {{ font: 800 46px {SANS}; fill: url(#acc); text-anchor: middle; letter-spacing: -1px; }}
  .lbl {{ font: 500 15px {SANS}; fill: {t["muted"]}; text-anchor: middle; }}
</style>
{"".join(cards)}
</svg>
'''


def divider(t, title, idx):
    w, h = 1200, 56
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">
<defs><linearGradient id="acc" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t["a1"]}"/><stop offset="1" stop-color="{t["a2"]}"/></linearGradient></defs>
<text x="0" y="38" style="font: 600 15px {MONO}; fill: {t["a2"]};">{idx:02d}</text>
<text x="40" y="38" style="font: 700 26px {SANS}; fill: {t["text"]};">{title}</text>
<rect x="0" y="52" width="{w}" height="1" fill="{t["border"]}"/>
<rect x="0" y="51" width="120" height="3" rx="1.5" fill="url(#acc)"/>
</svg>
'''


SECTIONS = ["Impact", "How I build AI agents", "Tech stack", "Featured work", "Let's connect"]

for name, t in THEMES.items():
    (OUT / f"banner-{name}.svg").write_text(banner(t), encoding="utf-8")
    (OUT / f"stats-{name}.svg").write_text(stats(t), encoding="utf-8")
    for i, s in enumerate(SECTIONS, 1):
        slug = s.lower().replace("'", "").replace(" ", "-")
        (OUT / f"h-{i:02d}-{slug}-{name}.svg").write_text(divider(t, s, i), encoding="utf-8")

print("\n".join(sorted(p.name for p in OUT.iterdir())))

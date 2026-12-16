"""Generate the profile README images (light + dark) into <repo>/assets.

The look follows roaa-altunsi.vercel.app: ink on warm paper, EB Garamond
headlines, Space Mono labels, and Roaa's own one-line drawings (scripts/art).
Fonts are subset and embedded in every SVG, so GitHub shows them exactly.

Usage:  pip install fonttools brotli
        python scripts/generate_assets.py .
"""
import base64
import html
import io
import re
import sys
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
HERE = Path(__file__).resolve().parent
OUT = ROOT / "assets"
OUT.mkdir(parents=True, exist_ok=True)

THEMES = {
    "light": dict(paper="#FBFBFA", ink="#0A0A0A", mid="#888888", line="#D8D5CE", warm="#F5F3EE"),
    "dark": dict(paper="#111110", ink="#F5F3EE", mid="#8C8984", line="#34332F", warm="#1A1918"),
}


# --------------------------------------------------------------------------- fonts
def _load(name, wght=None):
    f = TTFont(HERE / "fonts" / name)
    if wght is not None:
        f = instancer.instantiateVariableFont(f, {"wght": wght})
    buf = io.BytesIO()
    f.save(buf)
    return buf.getvalue()


FACES = {  # css family -> (font bytes, css descriptors)
    "RA Serif": (_load("EBGaramond[wght].ttf", 500), "font-weight:500;font-style:normal"),
    "RA Serif Italic": (_load("EBGaramond-Italic[wght].ttf", 500), "font-weight:500;font-style:italic"),
    "RA Mono": (_load("SpaceMono-Regular.ttf"), "font-weight:400;font-style:normal"),
}


def _subset_woff2(data, chars):
    font = TTFont(io.BytesIO(data))
    opts = subset.Options()
    opts.flavor = "woff2"
    opts.layout_features = ["kern", "liga", "onum", "lnum"]
    sub = subset.Subsetter(opts)
    sub.populate(text=chars)
    sub.subset(font)
    buf = io.BytesIO()
    font.flavor = "woff2"
    font.save(buf)
    return base64.b64encode(buf.getvalue()).decode()


def embed_fonts(svg):
    """Add @font-face rules for the faces the SVG uses, subset to its text."""
    texts = re.findall(r"<text[^>]*>(.*?)</text>", svg, flags=re.S)
    chars = html.unescape(re.sub(r"<[^>]+>", "", "".join(texts))) + " "
    rules = []
    for fam, (data, desc) in FACES.items():
        if f"'{fam}'" in svg:
            b64 = _subset_woff2(data, chars)
            rules.append(f"@font-face{{font-family:'{fam}';{desc};"
                         f"src:url(data:font/woff2;base64,{b64}) format('woff2');}}")
    return svg.replace("<style>", "<style>" + "".join(rules), 1)


SERIF = "'RA Serif', 'EB Garamond', Garamond, Georgia, serif"
ITALIC = "'RA Serif Italic', 'EB Garamond', Garamond, Georgia, serif"
MONO = "'RA Mono', 'Space Mono', Consolas, monospace"


def base_css(t):
    return f"""
  .s {{ font-family: {SERIF}; font-weight: 500; fill: {t["ink"]}; }}
  .i {{ font-family: {ITALIC}; font-style: italic; font-weight: 500; fill: {t["ink"]}; }}
  .m {{ font-family: {MONO}; font-size: 12px; letter-spacing: 2.4px; fill: {t["mid"]}; }}
  .ink {{ fill: {t["ink"]}; }}
  .mid {{ fill: {t["mid"]}; }}
  .hair {{ stroke: {t["line"]}; stroke-width: 1; }}
  .draw {{ stroke-dasharray: 1; animation: draw 2.4s cubic-bezier(.65,0,.25,1) both; }}
  @keyframes draw {{ from {{ stroke-dashoffset: 1; }} to {{ stroke-dashoffset: 0; }} }}
  @media (prefers-reduced-motion: reduce) {{ .draw, .wipe {{ animation: none !important; }} }}
"""


def esc(s):
    return html.escape(s, quote=False)


def svg_doc(w, h, label, css, body):
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
           f'role="img" aria-label="{html.escape(label)}">\n<style>{css}</style>\n{body}\n</svg>\n')
    return embed_fonts(doc)


# --------------------------------------------------------------------------- art
def art(name, x, y, h, color, opacity=1.0, uid=""):
    """Place one of Roaa's drawings, scaled to height h, recoloured to `color`."""
    src = (HERE / "art" / f"{name}.svg").read_text(encoding="utf-8")
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', src).group(1).split()]
    inner = re.search(r"<svg[^>]*>(.*)</svg>", src, flags=re.S).group(1)
    inner = re.sub(r"<(title|desc|metadata)>.*?</\1>", "", inner, flags=re.S)
    inner = re.sub(r'fill="(#1a1a1a|#000000|black)"', f'fill="{color}"', inner)
    inner = inner.replace('clip0_53_5', f'clip{uid}')
    w = h * vb[2] / vb[3]
    return (f'<svg x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" viewBox="{" ".join(map(str, vb))}" '
            f'opacity="{opacity}">{inner}</svg>'), w


def icon_paths(name):
    src = (HERE / "art" / "icons" / f"{name}.svg").read_text(encoding="utf-8")
    return re.findall(r'<path d="([^"]+)"', src)


ARROW = "↗"


# --------------------------------------------------------------------------- banner
def banner(t, mode):
    w, h = 1200, 470
    hero, hw = art("hero", 0, 0, 1, t["ink"], uid=mode)  # just to measure ratio
    art_h = 400
    art_x = 1150 - art_h * 752 / 901
    hero, _ = art("hero", art_x, 40, art_h, t["ink"], uid=mode)

    # fine concentric line texture, faded toward the text
    rings = "".join(f'<circle cx="1210" cy="-40" r="{r}"/>' for r in range(30, 1500, 7))

    css = base_css(t) + f"""
  .tex {{ fill: none; stroke: {t["line"]}; stroke-width: .8; }}
  .wipe {{ transform-origin: {art_x - 20:.0f}px 0; animation: wipe 3.2s cubic-bezier(.6,0,.2,1) .2s both; }}
  @keyframes wipe {{ from {{ transform: scaleX(0); }} to {{ transform: scaleX(1); }} }}
  .under {{ fill: none; stroke: {t["ink"]}; stroke-opacity: .45; stroke-width: 2.2; stroke-linecap: round;
           animation-delay: 1.2s; }}
"""
    body = f"""<defs>
  <clipPath id="card"><rect width="{w}" height="{h}" rx="8"/></clipPath>
  <linearGradient id="fade" x1="0" x2="1"><stop offset=".25" stop-color="#000"/><stop offset=".75" stop-color="#fff"/></linearGradient>
  <mask id="texmask"><rect width="{w}" height="{h}" fill="url(#fade)"/></mask>
  <mask id="reveal"><rect class="wipe" x="{art_x - 20:.0f}" y="0" width="{w - art_x + 20:.0f}" height="{h}" fill="#fff"/></mask>
</defs>
<g clip-path="url(#card)">
  <rect width="{w}" height="{h}" fill="{t["paper"]}"/>
  <g class="tex" mask="url(#texmask)">{rings}</g>
  <g mask="url(#reveal)">{hero}</g>
</g>
<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="8" fill="none" class="hair" stroke="{t["line"]}"/>

<line x1="72" y1="92" x2="100" y2="92" stroke="{t["mid"]}"/>
<text x="112" y="96" class="m">SOFTWARE ENGINEER &amp; MAKER</text>
<text x="66" y="208" class="s" font-size="118" letter-spacing="-2">Roaa</text>
<text x="66" y="312" class="s" font-size="118" letter-spacing="-2">Altunsi<tspan class="mid">.</tspan></text>
<path class="under draw" pathLength="1" transform="translate(70 322) scale(.95 .7)" d="M2 30 C 70 12, 130 36, 205 22 S 330 4, 398 16"/>
<text x="72" y="376" class="i" font-size="27">Thoughtful software, shaped with curiosity and care.</text>
<text x="72" y="420" class="m" fill="{t["ink"]}" style="fill:{t["ink"]}">FULL-STACK  ·  AGENTIC AI  ·  FRONTEND</text>
<text x="72" y="442" class="m">JEDDAH, SAUDI ARABIA — OPEN TO RIYADH / REMOTE</text>"""
    return svg_doc(w, h, "Roaa Altunsi, software engineer and maker: Full-Stack, Agentic AI, Frontend. "
                         "Jeddah, Saudi Arabia, open to Riyadh or remote.", css, body)


# --------------------------------------------------------------------------- section header
HEADERS = [
    ("work-in-motion", "01", "THE PATH SO FAR", "Work in ", "motion.", "most-right"),
    ("capabilities", "02", "STILL BECOMING", "A connected set of ", "capabilities.", "skills"),
    ("selected-work", "03", "A CLOSER LOOK", "Selected ", "work.", "card-art"),
]


def header(t, mode, num, kicker, lead, accent, art_name):
    w, h = 1200, 170
    drawing, aw = art(art_name, 0, 0, 140, t["ink"], uid=mode + art_name)
    drawing, _ = art(art_name, w - 140 * aw / 140, 10, 140, t["ink"], opacity=.85, uid=mode + art_name)
    body = f"""<text x="0" y="46" class="m"><tspan style="fill:{t["ink"]}">{num}</tspan>  —  {esc(kicker)}</text>
<text x="-3" y="118" class="s" font-size="58" letter-spacing="-1">{esc(lead)}<tspan class="i">{esc(accent)}</tspan></text>
{drawing}
<line x1="0" y1="168.5" x2="{w}" y2="168.5" class="hair"/>
<line x1="0" y1="168.5" x2="64" y2="168.5" stroke="{t["ink"]}" stroke-width="1.5"/>"""
    return svg_doc(w, h, f"{num} {lead}{accent}", base_css(t), body)


# --------------------------------------------------------------------------- stats
STATS = [
    ("75%", "LESS LLM INPUT", "TOKENS & COST"),
    ("12", "THIRD-PARTY", "INTEGRATIONS BUILT"),
    ("2+", "YEARS BUILDING", "PRODUCTION SOFTWARE"),
    ("4.98", "GPA OUT OF 5", "FIRST-CLASS HONORS"),
    ("1st", "PLACE, DTEDUHACK", "HACKATHON"),
]


def stats(t, mode):
    w, h, cw = 1200, 200, 240
    cols = []
    for i, (num, a, b) in enumerate(STATS):
        x = i * cw + (0 if i == 0 else 28)
        sep = f'<line x1="{i * cw + .5}" y1="34" x2="{i * cw + .5}" y2="166" class="hair"/>' if i else ""
        cols.append(f"""{sep}
<text x="{x}" y="112" class="s" font-size="80" letter-spacing="-2">{esc(num)}</text>
<text x="{x + 2}" y="148" class="m">{esc(a)}</text>
<text x="{x + 2}" y="168" class="m">{esc(b)}</text>""")
    label = "Impact: " + "; ".join(f"{n} {a.lower()} {b.lower()}" for n, a, b in STATS)
    return svg_doc(w, h, label, base_css(t), "".join(cols))


# --------------------------------------------------------------------------- skills
SKILLS = [
    ("AGENTIC AI", ["LangGraph", "Vercel AI SDK", "Tool calling", "RAG", "Context engineering",
                    "Prompt engineering", "OpenRouter", "E2B sandboxes"]),
    ("FRONTEND", ["Next.js", "React.js", "TypeScript", "Tailwind CSS", "Redux", "React Native",
                  "JavaScript", "UI/UX · Figma"]),
    ("BACKEND & DATA", ["PHP Laravel", "REST APIs", "RBAC", "OAuth 2.0 · Clerk", "Convex DB",
                        "PostgreSQL", "MySQL", "Firebase"]),
    ("SHIP & QUALITY", ["Vercel", "Git & GitHub", "Vitest", "Postman", "Jira", "Agile sprints",
                        "Payment gateways", "SEO"]),
]


def skills(t, mode):
    w, cw, row = 1200, 306, 48
    h = 70 + row * max(len(s) for _, s in SKILLS) + 12
    out, n = [], 0
    for c, (title, items) in enumerate(SKILLS):
        x = c * cw
        out.append(f'<text x="{x}" y="30" class="m" style="fill:{t["ink"]}">{esc(title)}</text>'
                   f'<line x1="{x}" y1="46.5" x2="{x + cw - 34}" y2="46.5" stroke="{t["ink"]}"/>')
        for r, name in enumerate(items):
            n += 1
            y = 88 + r * row
            out.append(f'<text x="{x}" y="{y}" class="m">{n:02d}</text>'
                       f'<text x="{x + 42}" y="{y + 1}" class="s" font-size="25">{esc(name)}</text>'
                       f'<line x1="{x}" y1="{y + 17.5}" x2="{x + cw - 34}" y2="{y + 17.5}" class="hair"/>')
    label = "Skills. " + " ".join(f"{t_.title()}: {', '.join(i)}." for t_, i in SKILLS)
    return svg_doc(w, h, label, base_css(t), "".join(out))


# --------------------------------------------------------------------------- project cards
PROJECTS = [
    dict(slug="spiders-ai", num="01", status="LIVE", title="Spiders AI",
         kicker="AGENT GRAPH AND ORGANIZATION CONTEXT",
         desc=["An agentic SaaS platform that lets", "teams act through an AI assistant", "across 12 connected tools."],
         tags="NEXT.JS · LANGGRAPH · CONVEX DB", action="VISIT SITE"),
    dict(slug="spiders-hr", num="02", status="BACKEND LEAD", title="Spiders HR",
         kicker="ROLE-BASED PEOPLE SYSTEM",
         desc=["An HR ERP system with dynamic RBAC", "across company, branch, department,", "and self access scopes."],
         tags="NEXT.JS · TYPESCRIPT · CONVEX DB", action="ON PORTFOLIO"),
    dict(slug="saiq-alber", num="03", status="VOLUNTEER", title="Saiq Alber",
         kicker="ROUTE, VEHICLE, AND CARE DESTINATION",
         desc=["A volunteer transport app that helps", "kidney patients get rides to their", "hospital appointments."],
         tags="REACT NATIVE · REDUX · FIREBASE", action="GOOGLE PLAY"),
    dict(slug="moed", num="04", status="DELL FINALIST", title="MOED",
         kicker="INTERVIEW DIALOGUE AND MODEL FEEDBACK",
         desc=["An AI interview simulation platform", "and my graduation project. I built", "its three AI models."],
         tags="PYTHON · NLP · TRANSFORMERS", action="WATCH DEMO"),
]


def card(t, mode, p):
    w, h = 600, 310
    paths = icon_paths(p["slug"])
    strokes = "".join(
        f'<path d="{d}" pathLength="1" class="draw" style="animation-delay:{.15 + i * .18:.2f}s"/>'
        for i, d in enumerate(paths))
    tx = 250
    desc = "".join(f'<text x="{tx}" y="{176 + i * 25}" class="s" font-size="19.5" '
                   f'fill-opacity=".86">{esc(line)}</text>' for i, line in enumerate(p["desc"]))
    css = base_css(t) + f"""
  .icon path {{ fill: none; stroke: {t["ink"]}; stroke-width: 3.4; stroke-linecap: round; stroke-linejoin: round; }}
"""
    body = f"""<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="8" fill="{t["paper"]}" stroke="{t["line"]}"/>
<line x1="222.5" y1="28" x2="222.5" y2="{h - 28}" class="hair"/>
<g class="icon" transform="translate(14 78) scale(.65)">{strokes}</g>
<text x="{tx}" y="48" class="m"><tspan style="fill:{t["ink"]}">{p["num"]}</tspan>  —  {esc(p["status"])}</text>
<text x="{tx - 2}" y="110" class="s" font-size="44" letter-spacing="-.5">{esc(p["title"])}</text>
<text x="{tx}" y="137" class="m" style="font-size:10.5px;letter-spacing:1.6px">{esc(p["kicker"])}</text>
{desc}
<text x="{tx}" y="{h - 26}" class="m" style="font-size:10.5px;letter-spacing:1.6px">{esc(p["tags"])}</text>
<text x="{w - 28}" y="48" class="m" text-anchor="end" style="fill:{t["ink"]};font-size:11px">{esc(p["action"])} {ARROW}</text>
<line x1="{w - 28 - (len(p["action"]) + 2) * 8.6:.0f}" y1="56.5" x2="{w - 28}" y2="56.5" stroke="{t["ink"]}" stroke-opacity=".5"/>"""
    label = f'{p["title"]}: {" ".join(p["desc"])} {p["tags"].title()}. {p["action"].title()}.'
    return svg_doc(w, h, label, css, body)


# --------------------------------------------------------------------------- footer
def footer(t, mode):
    w, h = 1200, 330
    laptop, lw = art("left-bottom", 0, 60, 250, t["ink"], uid=mode + "lb")
    leaves, _ = art("leaves", 1080, 70, 160, t["ink"], opacity=.7, uid=mode + "lv")
    body = f"""<line x1="0" y1=".5" x2="{w}" y2=".5" class="hair"/>
<line x1="0" y1=".5" x2="64" y2=".5" stroke="{t["ink"]}" stroke-width="1.5"/>
{laptop}
<text x="300" y="70" class="m"><tspan style="fill:{t["ink"]}">04</tspan>  —  SAY HELLO</text>
<text x="297" y="150" class="s" font-size="62" letter-spacing="-1">Let’s make something</text>
<text x="297" y="218" class="i" font-size="62" letter-spacing="-1">thoughtful.</text>
<text x="300" y="270" class="m" style="fill:{t["ink"]}">OPEN TO FULL-STACK, FRONTEND &amp; AGENTIC AI ROLES</text>
<text x="300" y="294" class="m">ONSITE IN JEDDAH OR RIYADH  ·  HYBRID  ·  REMOTE</text>
{leaves}"""
    return svg_doc(w, h, "Let's make something thoughtful. Open to Full-Stack, Frontend and Agentic AI roles: "
                         "onsite in Jeddah or Riyadh, hybrid, or remote.", base_css(t), body)


# --------------------------------------------------------------------------- write
for old in OUT.glob("*.svg"):
    old.unlink()

for mode, t in THEMES.items():
    files = {
        f"banner-{mode}.svg": banner(t, mode),
        f"stats-{mode}.svg": stats(t, mode),
        f"skills-{mode}.svg": skills(t, mode),
        f"footer-{mode}.svg": footer(t, mode),
    }
    for slug, num, kicker, lead, accent, art_name in HEADERS:
        files[f"h-{num}-{slug}-{mode}.svg"] = header(t, mode, num, kicker, lead, accent, art_name)
    for p in PROJECTS:
        files[f"card-{p['slug']}-{mode}.svg"] = card(t, mode, p)
    for name, svg in files.items():
        (OUT / name).write_text(svg, encoding="utf-8")

for f in sorted(OUT.iterdir()):
    print(f"{f.stat().st_size / 1024:6.1f} KB  {f.name}")

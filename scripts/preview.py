"""Preview the profile README locally, laid out like a GitHub profile page.

Usage:  pip install markdown
        python scripts/preview.py          (writes .preview/index.html and opens it)

Buttons on the page switch between light theme, dark theme and phone width.
This is a close approximation of GitHub's rendering, not an exact copy.
"""
import re
import sys
import webbrowser
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / ".preview"
OUT.mkdir(exist_ok=True)

text = (ROOT / "README.md").read_text(encoding="utf-8")
# GitHub renders Markdown inside <details>; python-markdown needs a hint.
text = text.replace("<details>", '<details markdown="1">')
text = re.sub(r"^  (\|.*)$", r"\1", text, flags=re.M)  # un-indent tables inside <details>
body = markdown.markdown(text, extensions=["tables", "md_in_html"])

CSS = "https://cdn.jsdelivr.net/npm/github-markdown-css@5/github-markdown-{}.css"

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>Preview · RoaaAltunsi/README.md</title>
<base href="{ROOT.as_uri()}/">
<link id="md-css" rel="stylesheet" href="{CSS.format('light')}">
<style>
  :root {{ --bg:#ffffff; --fg:#1f2328; --muted:#59636e; --border:#d1d9e0; --btn:#f6f8fa; }}
  body.dark {{ --bg:#0d1117; --fg:#f0f6fc; --muted:#9198a1; --border:#3d444d; --btn:#212830; }}
  body {{ margin:0; background:var(--bg); color:var(--fg);
         font:14px -apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans",Helvetica,Arial,sans-serif; }}
  .bar {{ position:sticky; top:0; z-index:9; display:flex; gap:8px; align-items:center; padding:10px 24px;
          background:var(--bg); border-bottom:1px solid var(--border); }}
  .bar b {{ margin-right:auto; }}
  .bar button {{ font:inherit; color:var(--fg); background:var(--btn); border:1px solid var(--border);
                 border-radius:6px; padding:5px 12px; cursor:pointer; }}
  .bar button.on {{ outline:2px solid #0969da; }}
  .layout {{ display:flex; gap:24px; max-width:1280px; margin:24px auto; padding:0 24px; }}
  .side {{ width:296px; flex:none; }}
  .avatar {{ width:296px; height:296px; border-radius:50%; border:1px solid var(--border);
             background:linear-gradient(135deg,#f5f3ee,#d8d5ce); }}
  .side h1 {{ font-size:24px; margin:16px 0 0; }} .side p {{ color:var(--muted); font-size:20px; margin:0; font-weight:300; }}
  .main {{ flex:1; min-width:0; }}
  .card {{ border:1px solid var(--border); border-radius:6px; padding:24px; }}
  .card .file {{ font-size:12px; color:var(--muted); margin-bottom:16px; font-family:ui-monospace,Consolas,monospace; }}
  .markdown-body {{ background:transparent; }}
  body.phone .side {{ display:none; }}
  body.phone .layout {{ max-width:none; width:375px; padding:0 12px; }}
  body.phone .card {{ padding:16px; }}
</style></head>
<body>
<div class="bar"><b>Local preview · RoaaAltunsi/README.md</b>
  <button data-theme="light" class="on">Light</button><button data-theme="dark">Dark</button>
  <button id="phone">Phone width</button><button id="replay">Replay animations</button></div>
<div class="layout">
  <aside class="side"><div class="avatar"></div><h1>Roaa Altunsi</h1><p>RoaaAltunsi</p></aside>
  <main class="main"><div class="card"><div class="file">RoaaAltunsi / README.md</div>
    <article class="markdown-body">{body}</article></div></main>
</div>
<script>
  // Remember each <picture>'s light and dark image so the buttons can switch them.
  const pics = [...document.querySelectorAll('picture')].map(p => {{
    const src = p.querySelector('source[media*="dark"]'), img = p.querySelector('img');
    const item = {{ img, light: img.getAttribute('src'), dark: src && src.getAttribute('srcset') }};
    if (src) src.remove();
    return item;
  }});
  function setTheme(t) {{
    document.body.classList.toggle('dark', t === 'dark');
    document.getElementById('md-css').href = '{CSS}'.replace('{{}}', t);
    pics.forEach(p => p.img.src = (t === 'dark' && p.dark) ? p.dark : p.light);
    document.querySelectorAll('[data-theme]').forEach(b => b.classList.toggle('on', b.dataset.theme === t));
  }}
  document.querySelectorAll('[data-theme]').forEach(b => b.onclick = () => setTheme(b.dataset.theme));
  document.getElementById('phone').onclick = e => {{
    e.target.classList.toggle('on', document.body.classList.toggle('phone'));
  }};
  document.getElementById('replay').onclick = () =>
    pics.forEach(p => p.img.src = p.img.src.split('?')[0] + '?r=' + Date.now());
  setTheme(matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
</script>
</body></html>
"""

out = OUT / "index.html"
out.write_text(page, encoding="utf-8")
print(out)
if "--no-open" not in sys.argv:
    webbrowser.open(out.as_uri())

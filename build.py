import pathlib, markdown
TPL = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>body{{font:17px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif;max-width:40rem;margin:3rem auto;padding:0 1.25rem;color:#1d1d1f;background:#fff}}
h1{{font-size:1.9rem;line-height:1.2}}h2{{margin-top:2rem;font-size:1.25rem}}a{{color:#0066cc}}code{{font-size:.95em}}
@media(prefers-color-scheme:dark){{body{{color:#f5f5f7;background:#000}}a{{color:#6cb4ff}}}}</style></head>
<body>{body}<footer style="margin-top:3rem;font-size:.85rem;opacity:.6"><a href="{home}">All apps</a></footer></body></html>
"""
root = pathlib.Path(__file__).parent
for src in root.rglob("*.md"):
    if src.name == "README.md":
        continue
    rel = src.relative_to(root)
    out = root / "index.html" if rel.name == "index.md" and rel.parent == pathlib.Path(".") else root / rel.parent / rel.stem / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    text = src.read_text()
    title = text.splitlines()[0].lstrip("# ").strip()
    home = "./" if out == root / "index.html" else "../../"
    out.write_text(TPL.format(title=title, body=markdown.markdown(text), home=home))
    print(out.relative_to(root))

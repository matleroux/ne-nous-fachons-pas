"""Prépare index.html pour GitHub Pages : insère les balises Open Graph (tools/og-meta.html)
dans le vrai <head> de la page exportée de l'artifact. Usage : python3 tools/deploy.py <index_artifact.html>"""
import sys, pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
src = pathlib.Path(sys.argv[1]).read_text(encoding="utf8")
meta = (root / "tools/og-meta.html").read_text(encoding="utf8").strip()
src = re.sub(r"<!--og-->.*?<!--/og-->", "", src, flags=re.S)
assert src.count("</head>") >= 1
src = src.replace("</head>", "<!--og-->" + meta + "<!--/og--></head>", 1)
(root / "index.html").write_text(src, encoding="utf8")
print("index.html prêt")

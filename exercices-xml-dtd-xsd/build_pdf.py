#!/usr/bin/env python3
"""Construit les PDF du cahier d'exercices XML a partir de index.html.

Usage : python3 build_pdf.py
Produit :
  - Exercices-XML-DTD-XSD-Corrige.pdf      (corriges visibles)
  - Exercices-XML-DTD-XSD-Sans-Corrige.pdf (version a rendre)
Necessite : pymupdf (pip install pymupdf)
"""
import re
from pathlib import Path
import pymupdf

HERE = Path(__file__).resolve().parent
SRC = HERE / "index.html"

html = SRC.read_text(encoding="utf-8")
body = re.search(r"<body>(.*)</body>", html, re.S).group(1)

# nettoyage : scripts, boutons, inputs
body = re.sub(r"<script\b.*?</script>", "", body, flags=re.S)
body = re.sub(r"<button\b.*?</button>", "", body, flags=re.S)
body = re.sub(r"<input\b[^>]*>", "", body)

# separer les spans colles (lignes meta : duree, niveau, cours)
body = body.replace("</span><span>", "</span> \u00b7 <span>")

# remplacer les pictogrammes ambigus par du texte (meilleur rendu impression)
body = body.replace("\u23f1 ", "Dur\u00e9e : ")   # horloge
body = body.replace("\u26d4 ", "")                # panneau d'interdiction
body = body.replace("\U0001f4a1 ", "")            # ampoule
body = body.replace("\u2705 ", "")                # coche verte
body = body.replace("\U0001f4da", "")             # livres
body = body.replace("\U0001f5a8 ", "")            # imprimante

# titre du hero (h1) : blanc sur fond bleu + suffixe selon la version
TITLE = "Exercices pour assimiler : DTD interne, DTD externe &amp; XSD"

CSS = """
body { font-family: sans-serif; font-size: 10pt; color: #222; line-height: 1.45; }
h1 { font-size: 20pt; color: #1e3a5f; }
h2 { font-size: 13.5pt; color: #1e40af; background-color: #eef2ff; padding: 6px; }
h3 { font-size: 11pt; color: #14408c; }
h4 { font-size: 10pt; color: #1e3a5f; }
p { margin: 4px 0; }
pre { background-color: #f6f6f6; padding: 7px; font-family: monospace; font-size: 8.3pt; border: 1px solid #ddd; }
code { font-family: monospace; font-size: 8.8pt; background-color: #f6f6f6; }
table { width: 100%; }
th { background-color: #eef2ff; }
td, th { border: 1px solid #999999; padding: 4px; font-size: 8.8pt; }
.hero { background-color: #1e3a5f; color: #ffffff; padding: 12px; }
.hero p { color: #ffffff; }
.hero h1 { color: #ffffff; }
.badge { background-color: #334155; color: #e2e8f0; padding: 2px 6px; }
.ok { color: #15803d; }
.bad { color: #b91c1c; }
.note { font-style: italic; color: #92400e; }
.corrige { background-color: #f0fdf4; border: 1px solid #86efac; padding: 8px; }
.corrige-title { color: #15803d; }
.conseil { background-color: #fffbeb; border-left: 4px solid #f59e0b; padding: 8px; }
.aide { background-color: #f1f5f9; border-left: 4px solid #94a3b8; padding: 8px; }
.notice { background-color: #eff6ff; border: 1px solid #bfdbfe; padding: 8px; }
.download { background-color: #f8fafc; border: 1px solid #e2e8f0; padding: 8px; }
.qcm-item { margin-left: 12px; }
.tag { font-size: 8pt; color: #666666; }
.meta { color: #475569; font-size: 9pt; }
.hint { color: #666666; font-size: 9pt; font-style: italic; }
.partie-intro { background-color: #f9fafb; border: 1px solid #e5e7eb; padding: 8px; }
hr { border: 1px solid #dddddd; }
a { color: #1d4ed8; }
"""


def transform(mode: str) -> str:
    b = body
    if mode == "sans":
        # supprimer completement les blocs corriges
        b = re.sub(r"<details[^>]*>.*?</details>", "", b, flags=re.S)
    else:
        b = re.sub(r"<details[^>]*>", '<div class="corrige">', b)
        b = b.replace("</details>", "</div>")
    b = re.sub(r"<summary[^>]*>", '<h3 class="corrige-title">', b)
    b = b.replace("</summary>", "</h3>")
    # options de QCM : puces
    b = b.replace("<label>", '<div class="qcm-item">\u2022 ')
    b = b.replace("</label>", "</div>")
    suffix = "\u2014 SANS CORRIG\u00c9S" if mode == "sans" else "\u2014 AVEC CORRIG\u00c9S"
    b = b.replace(TITLE, TITLE + " " + suffix)
    # h1 en blanc (style inline, sans dependre de la cascade)
    b = b.replace("<h1>", '<h1 style="color:#ffffff">')
    return f"<html><head><meta charset='utf-8'></head><body>{b}</body></html>"


def render(mode: str, out_path: Path, label: str):
    doc_html = transform(mode)
    story = pymupdf.Story(html=doc_html, user_css=CSS)
    mediabox = pymupdf.paper_rect("a4")
    where = mediabox + (42, 46, -42, -42)
    writer = pymupdf.DocumentWriter(str(out_path))
    more = 1
    while more:
        dev = writer.begin_page(mediabox)
        more, _ = story.place(where)
        story.draw(dev)
        writer.end_page()
    writer.close()

    # post-traitement : numero de page + signets + metadata
    doc = pymupdf.open(out_path)
    n = doc.page_count
    footer = f"Cahier d'exercices XML \u2014 DTD interne, DTD externe & XSD \u2014 {label}"
    for i, page in enumerate(doc):
        w = page.rect.width
        page.insert_text(
            pymupdf.Point(w / 2 - 190, page.rect.height - 22),
            footer,
            fontsize=7.5,
            fontname="helv",
            color=(0.45, 0.45, 0.45),
        )
        page.insert_text(
            pymupdf.Point(w / 2 + 150, page.rect.height - 22),
            f"Page {i + 1} / {n}",
            fontsize=7.5,
            fontname="helv",
            color=(0.45, 0.45, 0.45),
        )
    # signets (recherche des titres de sections)
    toc = []
    marks = [
        ("Partie A \u2014", "Partie A \u2014 DTD interne"),
        ("Partie B \u2014", "Partie B \u2014 DTD externe"),
        ("Partie C \u2014", "Partie C \u2014 XSD"),
        ("Partie D \u2014", "Partie D \u2014 Synth\u00e8se"),
        ("m\u00e9thode du cours", "Valider ses fichiers \u2014 m\u00e9thodes"),
    ]
    for needle, title in marks:
        for pno in range(n):
            if doc[pno].search_for(needle):
                toc.append([1, title, pno + 1])
                break
    if toc:
        doc.set_toc(toc)
    doc.set_metadata({
        "title": f"Cahier d'exercices XML \u2014 DTD interne, DTD externe & XSD ({label})",
        "subject": "Exercices corrig\u00e9s \u2014 Cours XML (L1 Ch.6, L2 Ch.1-2)",
        "author": "G\u00e9n\u00e9r\u00e9 \u00e0 partir du cours Cours_XML_Explication_Detaillee.pdf",
    })
    tmp = out_path.with_suffix(".tmp.pdf")
    doc.save(tmp)
    doc.close()
    tmp.replace(out_path)
    d = pymupdf.open(out_path)
    print(f"{out_path.name}: {d.page_count} pages, {out_path.stat().st_size // 1024} Ko")
    d.close()


render("corriges", HERE / "Exercices-XML-DTD-XSD-Corrige.pdf", "AVEC CORRIG\u00c9S")
render("sans", HERE / "Exercices-XML-DTD-XSD-Sans-Corrige.pdf", "SANS CORRIG\u00c9S")

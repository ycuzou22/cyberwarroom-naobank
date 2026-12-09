#!/usr/bin/env python3
"""Extrait le contenu texte d'un livrable non-code pour que les agents puissent le vérifier.

Usage : python3 scripts/lire_livrable.py <fichier> [<fichier> ...]
Formats : .xlsx/.xlsm (valeurs + formules), .csv, .docx, .pptx, .pdf (texte), .odt/.ods (via pandoc si dispo)
Dépendances : pip install openpyxl python-docx python-pptx pypdf
"""
import csv
import shutil
import subprocess
import sys
from pathlib import Path

MAX_LIGNES = 200  # par feuille Excel, pour ne pas noyer l'agent


def xlsx(p):
    from openpyxl import load_workbook
    wb_v = load_workbook(p, data_only=True, read_only=True)
    wb_f = load_workbook(p, data_only=False, read_only=True)
    for ws in wb_v.worksheets:
        ws_f = wb_f[ws.title]
        print(f"\n### Feuille « {ws.title} » ({ws.max_row} lignes × {ws.max_column} colonnes)")
        vides = 0
        total = 0
        for i, (row, row_f) in enumerate(zip(ws.iter_rows(), ws_f.iter_rows())):
            if i >= MAX_LIGNES:
                print(f"… tronqué après {MAX_LIGNES} lignes")
                break
            cells = []
            for c, cf in zip(row, row_f):
                total += 1
                v = c.value
                if v is None or v == "":
                    vides += 1
                f = cf.value if isinstance(cf.value, str) and cf.value.startswith("=") else None
                txt = "" if v is None else str(v)
                if f:
                    txt += f" [{f}]" if txt else f"(non calculé) [{f}]"
                cells.append(txt)
            if any(cells):
                print(" | ".join(cells))
        if total:
            print(f"→ cellules vides : {vides}/{total} ({100 * vides // total} %)")


def csv_(p):
    with open(p, newline="", encoding="utf-8", errors="replace") as fh:
        for i, row in enumerate(csv.reader(fh)):
            if i >= MAX_LIGNES:
                print("… tronqué")
                break
            print(" | ".join(row))


def docx(p):
    import docx as d
    doc = d.Document(p)
    for para in doc.paragraphs:
        if para.text.strip():
            style = para.style.name if para.style is not None else ""
            prefix = "#" * int(style[-1]) + " " if style.startswith("Heading") and style[-1].isdigit() else ""
            print(prefix + para.text)
    for t_i, table in enumerate(doc.tables, 1):
        print(f"\n### Tableau {t_i}")
        for row in table.rows:
            print(" | ".join(c.text.strip() for c in row.cells))
    print(f"\n→ {sum(len(p.text.split()) for p in doc.paragraphs)} mots, {len(doc.tables)} tableaux")


def pptx(p):
    from pptx import Presentation
    prs = Presentation(p)
    for i, slide in enumerate(prs.slides, 1):
        print(f"\n### Slide {i}")
        for shape in slide.shapes:
            if shape.has_text_frame and shape.text_frame.text.strip():
                print(shape.text_frame.text)
        if slide.has_notes_slide and slide.notes_slide.notes_text_frame.text.strip():
            print(f"[notes] {slide.notes_slide.notes_text_frame.text}")


def pdf(p):
    from pypdf import PdfReader
    r = PdfReader(p)
    mots = 0
    for i, page in enumerate(r.pages, 1):
        t = page.extract_text() or ""
        mots += len(t.split())
        print(f"\n### Page {i}\n{t}")
    print(f"\n→ {len(r.pages)} pages, {mots} mots"
          + (" — peu ou pas de texte : PDF scanné ? Ouvre-le avec l'outil Read." if mots < 20 * len(r.pages) else ""))


def pandoc(p):
    if not shutil.which("pandoc"):
        raise RuntimeError("pandoc non installé")
    print(subprocess.run(["pandoc", str(p), "-t", "plain"], capture_output=True, text=True, check=True).stdout)


LECTEURS = {".xlsx": xlsx, ".xlsm": xlsx, ".csv": csv_, ".docx": docx, ".pptx": pptx,
            ".pdf": pdf, ".odt": pandoc, ".ods": pandoc, ".odp": pandoc}


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for arg in sys.argv[1:]:
        p = Path(arg)
        print(f"\n================ {p} ================")
        if not p.exists():
            print("introuvable")
            continue
        lecteur = LECTEURS.get(p.suffix.lower())
        if not lecteur:
            print(f"format {p.suffix} non géré — essaie l'outil Read")
            continue
        try:
            lecteur(p)
        except ImportError as e:
            print(f"dépendance manquante ({e.name}) : pip install openpyxl python-docx python-pptx pypdf")
        except Exception as e:  # fichier corrompu, protégé par mot de passe…
            print(f"lecture impossible : {type(e).__name__}: {e}")


if __name__ == "__main__":
    main()

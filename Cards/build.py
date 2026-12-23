#!/usr/bin/env python3
"""Quick-reference cards -> LaTeX.

  build.py preview mechanics/01-03   one card on its own A7 page (Cards/out/preview-mechanics-01-03.tex)
  build.py sheets                    all cards, 8 per A4 sheet (Cards/out/sheets.tex)

Card sources: Cards/<syllabus>/<NN>.tex, holding only the card body (\\cardhead, \\mainf, …).
Order = the book's order: mechanics, molecular, electrostatics; inside each, file-name order (= syllabus order).
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "out"
SYLLABI = ["mechanics", "molecular", "electrostatics"]


def cards():
    for s in SYLLABI:
        d = ROOT / s
        if d.exists():
            yield from sorted(d.glob("*.tex"))


def body(path):
    return path.read_text(encoding="utf-8").strip()


def head(paper):
    return (f"\\documentclass{{article}}\n\\usepackage[paperwidth={paper[0]},paperheight={paper[1]},margin=0mm]{{geometry}}\n"
            "\\input{../preamble.tex}\n\\pagestyle{empty}\n\\begin{document}\n")


def measured(path):
    # The measure environment reports CARD-OK / CARD-OVERFULL in the log; it prints nothing.
    return f"\\typeout{{CARD-NAME: {path.parent.name}/{path.stem}}}\n\\begin{{measure}}\n{body(path)}\n\\end{{measure}}\n"


SLOTS = "ABCDEFGH"


def built(path, j):
    return f"\\begin{{card}}{{\\cardslot{SLOTS[j]}}}\n{body(path)}\n\\end{{card}}%\n"


def placed(j, col, row):
    x = f"{col * 105 + 3.5:.2f}mm"
    y = f"{-(row * 74.25 + 3.5):.2f}mm"
    return f"\\node[anchor=north west,inner sep=0] at ($(current page.north west)+({x},{y})$) {{\\usebox{{\\cardslot{SLOTS[j]}}}}};\n"


CUTS = r"""\draw[cutline,line width=0.2pt] ($(current page.north west)+(\cardW,0)$) -- ($(current page.south west)+(\cardW,0)$);
\foreach \r in {1,2,3} {\draw[cutline,line width=0.2pt] ($(current page.north west)+(0,-\r\cardH)$) -- ($(current page.north east)+(0,-\r\cardH)$);}
"""


def preview(name):
    path = ROOT / f"{name}.tex"
    tex = head(("105mm", "74.25mm")) + measured(path) + built(path, 0)
    tex += "\\begin{tikzpicture}[remember picture,overlay]\n" + placed(0, 0, 0)
    tex += "\\draw[cutline,line width=0.3pt] (current page.south west) rectangle (current page.north east);\n\\end{tikzpicture}\n\\null\n\\end{document}\n"
    out = OUT / f"preview-{name.replace('/', '-')}.tex"
    out.write_text(tex, encoding="utf-8")
    print(out)


def sheets():
    paths = list(cards())
    tex = head(("210mm", "297mm"))
    for i in range(0, len(paths), 8):
        group = paths[i:i + 8]
        tex += "".join(measured(p) + built(p, j) for j, p in enumerate(group))
        tex += "\\begin{tikzpicture}[remember picture,overlay]\n"
        for j in range(len(group)):
            tex += placed(j, j % 2, j // 2)
        tex += CUTS + "\\end{tikzpicture}\n\\null\\newpage\n"
    tex += "\\end{document}\n"
    out = OUT / "sheets.tex"
    out.write_text(tex, encoding="utf-8")
    print(out, f"({len(paths)} cards, {(len(paths) + 7) // 8} sheets)")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    if len(sys.argv) >= 3 and sys.argv[1] == "preview":
        preview(sys.argv[2])
    elif len(sys.argv) >= 2 and sys.argv[1] == "sheets":
        sheets()
    else:
        sys.exit(__doc__)

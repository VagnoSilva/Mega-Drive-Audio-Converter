"""Gera os manuais em PDF (português e inglês) a partir de docs/manual/manual_pt.md e manual_en.md.

    python docs/manual/build_manual.py            # gera os dois na raiz do projeto
    python docs/manual/build_manual.py pt         # só o português

Formato do .md (um subconjunto simples de Markdown):
    ---                       cabeçalho com title, subtitle, description, note, footer, toc, pdf_title
    # Capítulo                (começa página nova e entra no sumário)
    ## Seção                  (entra no sumário)
    parágrafo com **negrito**, `código` e *itálico*
    - item de lista
    > **Dica.** caixa azul             ! **Atenção.** caixa amarela
    <!-- cols: 0.2,0.4,0.4 -->        (largura relativa das colunas da próxima tabela)
    | Cabeçalho | ... |               |---|---| e as linhas; <br> quebra a linha dentro da célula
    ```                                bloco de código
Precisa do ReportLab (pip install reportlab) e das fontes DejaVu (vêm junto, em docs/manual/fonts).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, Flowable, Frame, ListFlowable, ListItem, NextPageTemplate, PageBreak,
    PageTemplate, Paragraph, Preformatted, Spacer, Table, TableStyle,
)
from reportlab.platypus.tableofcontents import TableOfContents

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent

TEXT = colors.Color(0.113725, 0.152941, 0.2)
BLUE = colors.Color(0.121569, 0.372549, 0.682353)
GREY = colors.Color(0.556863, 0.576471, 0.6)
SUB = colors.Color(0.290196, 0.333333, 0.384314)
HEAD_BG = colors.Color(0.901961, 0.929412, 0.960784)
TIP_BG = colors.Color(0.933333, 0.956863, 0.984314)
WARN_BG = colors.Color(0.992157, 0.952941, 0.890196)
LINE = colors.Color(0.72549, 0.768627, 0.815686)
WARN_LINE = colors.Color(0.89, 0.78, 0.56)


def _fonts():
    dirs = [HERE / "fonts", Path("/usr/share/fonts/truetype/dejavu"), Path("C:/Windows/Fonts")]
    names = {"DejaVu": "DejaVuSans.ttf", "DejaVu-Bold": "DejaVuSans-Bold.ttf",
             "DejaVu-Oblique": "DejaVuSans-Oblique.ttf", "DejaVu-BoldOblique": "DejaVuSans-BoldOblique.ttf",
             "DejaVuMono": "DejaVuSansMono.ttf"}
    for name, f in names.items():
        for d in dirs:
            if (d / f).is_file():
                pdfmetrics.registerFont(TTFont(name, str(d / f)))
                break
        else:
            raise SystemExit(f"fonte {f} não encontrada (coloque as fontes DejaVu em {HERE / 'fonts'})")
    from reportlab.pdfbase.pdfmetrics import registerFontFamily
    registerFontFamily("DejaVu", normal="DejaVu", bold="DejaVu-Bold", italic="DejaVu-Oblique",
                       boldItalic="DejaVu-BoldOblique")


ST = {}


def _styles():
    ST["body"] = ParagraphStyle("body", fontName="DejaVu", fontSize=9.6, leading=14, textColor=TEXT,
                                spaceAfter=6, alignment=TA_LEFT)
    ST["h1"] = ParagraphStyle("h1", parent=ST["body"], fontName="DejaVu-Bold", fontSize=17, leading=22,
                              textColor=BLUE, spaceBefore=0, spaceAfter=10, keepWithNext=1)
    ST["h2"] = ParagraphStyle("h2", parent=ST["body"], fontName="DejaVu-Bold", fontSize=11.5, leading=15,
                              spaceBefore=10, spaceAfter=6, keepWithNext=1)
    ST["li"] = ParagraphStyle("li", parent=ST["body"], spaceAfter=2)
    ST["cell"] = ParagraphStyle("cell", fontName="DejaVu", fontSize=8.2, leading=11, textColor=TEXT)
    ST["cellh"] = ParagraphStyle("cellh", parent=ST["cell"], fontName="DejaVu-Bold")
    ST["tip"] = ParagraphStyle("tip", parent=ST["body"], fontSize=8.6, leading=12.5, spaceAfter=0)
    ST["code"] = ParagraphStyle("code", fontName="DejaVuMono", fontSize=8.4, leading=11, textColor=TEXT,
                                leftIndent=6, spaceBefore=2)
    ST["toc1"] = ParagraphStyle("toc1", fontName="DejaVu-Bold", fontSize=10, leading=13, textColor=TEXT,
                                spaceBefore=6)
    ST["toc2"] = ParagraphStyle("toc2", fontName="DejaVu", fontSize=9, leading=11.5, textColor=TEXT,
                                leftIndent=14)
    ST["ctitle"] = ParagraphStyle("ctitle", fontName="DejaVu-Bold", fontSize=28, leading=34, textColor=BLUE)
    ST["csub"] = ParagraphStyle("csub", fontName="DejaVu", fontSize=11, leading=15, textColor=SUB, spaceAfter=4)
    ST["cnote"] = ParagraphStyle("cnote", fontName="DejaVu", fontSize=7.5, leading=10, textColor=SUB)


def inline(s: str) -> str:
    """**negrito**, `código`, *itálico* → marcação do ReportLab (escapando o resto)."""
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    s = re.sub(r"`([^`]+)`", r'<font name="DejaVuMono">\1</font>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)([^*]+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", s)
    return s


class Anchor(Flowable):
    """Marca um título para o sumário e para os favoritos do PDF."""

    def __init__(self, level, text, key):
        super().__init__()
        self.level, self.text, self.key = level, text, key

    def wrap(self, *a):
        return 0, 0

    def draw(self):
        self.canv.bookmarkPage(self.key)
        self.canv.addOutlineEntry(self.text, self.key, level=self.level, closed=self.level > 0)


class Box(Flowable):
    """Caixa de dica (azul) ou atenção (amarela) do tamanho da coluna."""

    def __init__(self, paras, warn=False):
        super().__init__()
        self.paras = paras
        self.warn = warn

    def wrap(self, aw, ah):
        self.w = aw + 12
        self.inner = [Paragraph(inline(p), ST["tip"]) for p in self.paras]
        self.hs = [p.wrap(self.w - 14, ah)[1] for p in self.inner]
        self.h = sum(self.hs) + 4 * (len(self.hs) - 1) + 16
        return aw, self.h

    def draw(self):
        c = self.canv
        c.saveState()
        c.setFillColor(WARN_BG if self.warn else TIP_BG)
        c.setStrokeColor(WARN_LINE if self.warn else LINE)
        c.setLineWidth(0.6)
        c.rect(-6, 0, self.w, self.h, fill=1, stroke=1)
        y = self.h - 8
        for p, h in zip(self.inner, self.hs):
            y -= h
            p.drawOn(c, 1, y)
            y -= 4
        c.restoreState()


class Doc(BaseDocTemplate):
    def __init__(self, path, meta, **kw):
        super().__init__(str(path), pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm, topMargin=2 * cm,
                         bottomMargin=2.2 * cm, title=meta.get("pdf_title", ""), author="Mega Drive Audio Converter",
                         subject=meta.get("subject", ""), **kw)
        self.meta = meta
        fr = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id="f")
        self.addPageTemplates([PageTemplate("cover", [fr]),
                               PageTemplate("normal", [fr], onPage=self._footer)])
        self._seen = 0

    def _footer(self, c, doc):
        c.saveState()
        c.setStrokeColor(LINE)
        c.setLineWidth(0.5)
        c.line(self.leftMargin, 40, A4[0] - self.rightMargin, 40)
        c.setFont("DejaVu", 7.5)
        c.setFillColor(GREY)
        c.drawString(self.leftMargin, 28, self.meta["footer"])
        c.drawRightString(A4[0] - self.rightMargin, 28, str(doc.page))
        c.restoreState()

    def afterFlowable(self, f):
        if isinstance(f, Anchor):
            self.notify("TOCEntry", (f.level, f.text, self.page, f.key))


def parse(md: str):
    meta, body = {}, md
    if md.startswith("---"):
        head, body = md[3:].split("\n---", 1)
        for line in head.strip().splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip()
    return meta, body


def build(md_path: Path, out_path: Path) -> int:
    meta, body = parse(md_path.read_text(encoding="utf-8"))
    story = []
    # capa
    story += [Spacer(1, 250), Paragraph(inline(meta["title"]), ST["ctitle"]), Spacer(1, 6),
              Paragraph(inline(meta["subtitle"]), ST["csub"]), Paragraph(inline(meta["description"]), ST["csub"]),
              Spacer(1, 90), Paragraph(inline(meta.get("note", "")), ST["cnote"]),
              NextPageTemplate("normal"), PageBreak()]
    toc = TableOfContents(dotsMinLevel=1)
    toc.levelStyles = [ST["toc1"], ST["toc2"]]
    story += [Paragraph(inline(meta.get("toc", "Sumário")), ST["h1"]), toc]

    lines = body.splitlines()
    i, n_key, cols = 0, 0, None
    para: list[str] = []

    def flush():
        if para:
            story.append(Paragraph(inline(" ".join(para)), ST["body"]))
            para.clear()

    while i < len(lines):
        ln = lines[i].rstrip()
        if not ln.strip():
            flush()
            i += 1
            continue
        if ln.startswith("# ") or ln.startswith("## "):
            flush()
            lvl = 0 if ln.startswith("# ") else 1
            text = ln[2 + lvl:].strip()
            n_key += 1
            key = f"s{n_key}"
            if lvl == 0:
                story.append(PageBreak())
            st = ST["h1"] if lvl == 0 else ST["h2"]
            story += [Anchor(lvl, text, key), Paragraph(inline(text), st)]
            i += 1
            continue
        if ln.startswith("- "):
            flush()
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(ListItem(Paragraph(inline(lines[i][2:].strip()), ST["li"]), leftIndent=14,
                                      value="•"))
                i += 1
            story.append(ListFlowable(items, bulletType="bullet", start="•", leftIndent=14, bulletFontSize=9,
                                      bulletOffsetY=0, spaceAfter=6))
            continue
        if ln.startswith("> ") or ln.startswith("! "):
            flush()
            mark = ln[0]
            ps = []
            while i < len(lines) and lines[i].startswith(mark + " "):
                ps.append(lines[i][2:].strip())
                i += 1
            story += [Spacer(1, 4), Box(ps, warn=mark == "!"), Spacer(1, 8)]
            continue
        if ln.startswith("<!-- cols:"):
            cols = [float(x) for x in ln[len("<!-- cols:"):-3].split(",")]
            i += 1
            continue
        if ln.startswith("|"):
            flush()
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                r = lines[i].strip()
                if not re.match(r"^\|(\s*-+\s*\|)+$", r):
                    cells = [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", r.strip("|"))]
                    rows.append(cells)
                i += 1
            story.append(make_table(rows, cols))
            story.append(Spacer(1, 10))
            cols = None
            continue
        if ln.startswith("```"):
            flush()
            i += 1
            code = []
            while i < len(lines) and not lines[i].startswith("```"):
                code.append(lines[i])
                i += 1
            i += 1
            story += [Preformatted("\n".join(code), ST["code"]), Spacer(1, 8)]
            continue
        para.append(ln.strip())
        i += 1
    flush()

    doc = Doc(out_path, meta)
    doc.multiBuild(story)
    return doc.page


def make_table(rows, cols):
    n = max(len(r) for r in rows)
    rows = [r + [""] * (n - len(r)) for r in rows]
    width = A4[0] - 4 * cm
    cols = cols if cols and len(cols) == n else [1 / n] * n
    tot = sum(cols)
    cw = [width * c / tot for c in cols]

    def cell(t, head):
        st = ST["cellh"] if head else ST["cell"]
        parts = [p.strip() for p in t.split("<br>")]
        if head:
            parts = [p.replace("**", "") for p in parts]
        return Paragraph("<br/>".join(inline(p) for p in parts), st)

    data = [[cell(c, k == 0) for c in r] for k, r in enumerate(rows)]
    t = Table(data, colWidths=cw, repeatRows=1, hAlign="CENTER")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), HEAD_BG),
        ("GRID", (0, 0), (-1, -1), 0.5, LINE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    return t


def main(argv):
    _fonts()
    _styles()
    langs = argv[1:] or ["pt", "en"]
    for lang in langs:
        src = HERE / f"manual_{lang}.md"
        out = ROOT / ("Manual_Mega_Drive_Audio_Converter.pdf" if lang == "pt"
                      else "Manual_Mega_Drive_Audio_Converter_EN.pdf")
        pages = build(src, out)
        print(f"{out.name}: {pages} páginas")


if __name__ == "__main__":
    main(sys.argv)

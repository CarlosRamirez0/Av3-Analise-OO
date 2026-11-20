from __future__ import annotations

from io import BytesIO
from pathlib import Path

from pypdf import PdfReader, PdfWriter
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from content_loader import load_document


def _table_from_section(section):
    for item in section if isinstance(section, list) else [section]:
        if isinstance(item, tuple) and item and item[0] == "table":
            return item[1]
    return []


def gerar(destino: Path, sumario: list[tuple[str, int]]) -> bytes:
    regular = Path(r"C:\Windows\Fonts\times.ttf")
    bold = Path(r"C:\Windows\Fonts\timesbd.ttf")
    if regular.exists() and bold.exists():
        pdfmetrics.registerFont(TTFont("PreTextual", str(regular)))
        pdfmetrics.registerFont(TTFont("PreTextual-Bold", str(bold)))
        font, font_bold = "PreTextual", "PreTextual-Bold"
    else:
        font, font_bold = "Times-Roman", "Times-Bold"

    _, _, source_sections = load_document("00-elementos-pre-textuais.md")
    sections = dict(source_sections)

    def fields(section_name):
        rows = _table_from_section(sections[section_name])
        return {str(row[0]): str(row[1]) for row in rows[1:]}

    cover = fields("Capa")
    title_page = fields("Folha de rosto")
    summary = sections["Resumo"]
    keywords = sections["Palavras-chave"]
    keywords_text = keywords if isinstance(keywords, str) else " ".join(str(item) for item in keywords)
    glossary_pages = []
    for title, content in source_sections:
        if title.startswith("GLOSSÁRIO"):
            rows = _table_from_section(content)
            glossary_pages.append((title, rows[1:]))

    heading = ParagraphStyle("PreHeading", fontName=font_bold, fontSize=12,
                             leading=18, alignment=TA_CENTER, spaceAfter=8 * mm)
    body = ParagraphStyle("PreBody", fontName=font, fontSize=12, leading=18,
                          alignment=TA_JUSTIFY, firstLineIndent=12.5 * mm, spaceAfter=5 * mm)
    compact = ParagraphStyle("PreCompact", fontName=font, fontSize=12, leading=14,
                             spaceAfter=1 * mm)
    centered = ParagraphStyle("PreCentered", parent=compact, alignment=TA_CENTER)

    cover_stream = BytesIO()
    page = canvas.Canvas(cover_stream, pagesize=A4)
    w, h = A4
    page.setFont(font, 12)
    page.drawCentredString(w / 2, h - 34 * mm, cover["Instituição"])
    page.drawCentredString(w / 2, h - 43 * mm, cover["Curso"])
    integrantes = cover["Integrantes"].replace("<br/>", "\n").replace("<br>", "\n").splitlines()
    first_name_y = h - 86 * mm
    for index, nome in enumerate(integrantes):
        page.drawCentredString(w / 2, first_name_y - index * 6 * mm, nome)
    page.setFont(font_bold, 12)
    page.drawCentredString(w / 2, h / 2 + 8 * mm, cover["Título"])
    page.drawCentredString(w / 2, h / 2 - 1 * mm, cover["Solução"])
    page.setFont(font, 12)
    page.drawCentredString(w / 2, h / 2 - 14 * mm, cover["Natureza"])
    page.drawCentredString(w / 2, 30 * mm, cover["Cidade"])
    page.drawCentredString(w / 2, 20 * mm, cover["Ano"])
    page.showPage()
    page.save()

    story = [
        Spacer(1, 25 * mm),
        Paragraph("FOLHA DE ROSTO (CONTRACAPA)", heading),
        Paragraph(title_page["Instituição"], heading),
        Paragraph(title_page["Curso / unidade curricular"], centered),
        Spacer(1, 30 * mm),
        Paragraph(title_page["Integrantes"], heading),
        Spacer(1, 30 * mm),
        Paragraph(title_page["Título"], heading),
        Paragraph(title_page["Solução"], heading),
        Spacer(1, 15 * mm),
        Paragraph(title_page["Natureza"], ParagraphStyle(
            "Nature", parent=compact, leftIndent=70 * mm, alignment=TA_JUSTIFY)),
        Spacer(1, 20 * mm),
        Paragraph(title_page["Cidade"], heading),
        Paragraph(title_page["Ano"], heading),
        PageBreak(),
        Paragraph("SUMÁRIO", heading),
    ]

    def table(rows, widths):
        obj = Table(rows, colWidths=widths, repeatRows=1, hAlign="LEFT")
        obj.setStyle(TableStyle([
            ("FONTNAME", (0, 0), (-1, 0), font_bold),
            ("GRID", (0, 0), (-1, -1), 0.4, colors.black),
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E5E5E5")),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 3),
            ("RIGHTPADDING", (0, 0), (-1, -1), 3),
            ("TOPPADDING", (0, 0), (-1, -1), 0.5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 0.5),
        ]))
        return obj

    toc_rows = [[Paragraph("Seção", compact), Paragraph("Página", compact)]]
    toc_rows += [[Paragraph(name, compact), Paragraph(str(num), compact)] for name, num in sumario]
    story += [table(toc_rows, [145 * mm, 15 * mm]), PageBreak()]

    for index, (glossary_title, terms) in enumerate(glossary_pages):
        if index:
            story.append(PageBreak())
        glossary_heading = ParagraphStyle(
            f"GlossaryHeading{index}", parent=heading, spaceAfter=1 * mm)
        story.append(Paragraph(glossary_title, glossary_heading))
        table_rows = [[Paragraph("Termo", compact), Paragraph("Definição", compact)]]
        table_rows += [[Paragraph(str(term), compact), Paragraph(str(definition), compact)]
                       for term, definition in terms]
        story.append(table(table_rows, [45 * mm, 115 * mm]))

    story += [PageBreak(), Paragraph("RESUMO", heading)]
    summary_items = summary if isinstance(summary, list) else [summary]
    for paragraph in summary_items:
        story.append(Paragraph(str(paragraph), body))
    story.append(Paragraph("Palavras-chave: " + keywords_text, compact))

    content_stream = BytesIO()
    doc = SimpleDocTemplate(content_stream, pagesize=A4, rightMargin=20 * mm,
                            leftMargin=30 * mm, topMargin=30 * mm, bottomMargin=20 * mm,
                            title="Elementos pré-textuais — Dossiê PPI", author="Equipe AV3")
    doc.build(story)
    writer = PdfWriter()
    writer.append(PdfReader(cover_stream))
    writer.append(PdfReader(content_stream))
    for page_index, pdf_page in enumerate(writer.pages):
        if page_index == 0:
            continue
        width = float(pdf_page.mediabox.width)
        height = float(pdf_page.mediabox.height)
        overlay = BytesIO()
        number_canvas = canvas.Canvas(overlay, pagesize=(width, height))
        number_canvas.setFillColor(colors.white)
        number_canvas.rect(width - 30 * mm, height - 25 * mm, 12 * mm, 8 * mm, fill=1, stroke=0)
        number_canvas.setFillColor(colors.black)
        number_canvas.setFont(font, 10)
        number_canvas.drawRightString(width - 20 * mm, height - 20 * mm, str(page_index))
        number_canvas.showPage()
        number_canvas.save()
        overlay.seek(0)
        pdf_page.merge_page(PdfReader(overlay).pages[0])
    output = BytesIO()
    writer.write(output)
    data = output.getvalue()
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_bytes(data)
    return data

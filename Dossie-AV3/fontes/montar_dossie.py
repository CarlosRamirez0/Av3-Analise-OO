"""Monta o dossiê final a partir dos PDFs temáticos separados.

Uso (na raiz do projeto):
    python Dossie-AV3/fontes/montar_dossie.py

O script também funciona quando chamado de outro diretório. Ele localiza os
PDFs por nome dentro de Dossie-AV3/PDFs, gera capa/encerramento e grava
Dossie-AV3/PDFs/Dossie-AV3-completo.pdf. Os PDFs de origem são preservados.
"""
from __future__ import annotations

from io import BytesIO
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
    PageBreak,
)
from pypdf import PdfReader, PdfWriter
from pypdf._page import PageObject
from content_loader import load_document
from elementos_pre_textuais import gerar as gerar_elementos_pre_textuais


ROOT = Path(__file__).resolve().parents[1]
PDF_ROOT = ROOT / "PDFs"
OUTPUT = PDF_ROOT / "Dossie-AV3-completo.pdf"
FRONT_OUTPUT = PDF_ROOT / "00-Elementos-pre-textuais" / "00-elementos-pre-textuais.pdf"

INK = colors.black
BLUE = colors.black
MUTED = colors.black

FONT_REGULAR = Path(r"C:\Windows\Fonts\times.ttf")
FONT_BOLD = Path(r"C:\Windows\Fonts\timesbd.ttf")
if FONT_REGULAR.exists() and FONT_BOLD.exists():
    pdfmetrics.registerFont(TTFont("TimesDossie", str(FONT_REGULAR)))
    pdfmetrics.registerFont(TTFont("TimesDossie-Bold", str(FONT_BOLD)))
    FONT, FONT_BOLD_NAME = "TimesDossie", "TimesDossie-Bold"
else:
    FONT, FONT_BOLD_NAME = "Helvetica", "Helvetica-Bold"

STYLES = {
    "eyebrow": ParagraphStyle(
        "Eyebrow", fontName=FONT, fontSize=10, leading=12, textColor=MUTED
    ),
    "title": ParagraphStyle(
        "Title", fontName=FONT_BOLD_NAME, fontSize=12, leading=18,
        textColor=INK, alignment=TA_CENTER, spaceAfter=8 * mm
    ),
    "subtitle": ParagraphStyle(
        "Subtitle", fontName=FONT, fontSize=12, leading=18,
        textColor=INK, spaceAfter=8 * mm, alignment=TA_CENTER
    ),
    "heading": ParagraphStyle(
        "Heading", fontName=FONT_BOLD_NAME, fontSize=12, leading=18,
        textColor=INK, spaceBefore=5 * mm, spaceAfter=3 * mm
    ),
    "body": ParagraphStyle(
        "Body", fontName=FONT, fontSize=12, leading=18,
        textColor=INK, alignment=TA_JUSTIFY, firstLineIndent=12.5 * mm, spaceAfter=3 * mm
    ),
    "small": ParagraphStyle(
        "Small", fontName=FONT, fontSize=10, leading=12, textColor=MUTED
    ),
}


def footer(canvas, doc):
    canvas.saveState()
    # Pagination is applied once to the compiled dossier at the upper right.
    canvas.restoreState()


def make_closing() -> bytes:
    stream = BytesIO()
    doc = SimpleDocTemplate(
        stream, pagesize=A4, rightMargin=20 * mm, leftMargin=30 * mm,
        topMargin=30 * mm, bottomMargin=20 * mm, title="Conclusão e referências",
        author="Equipe AV3",
    )
    _, _, sections = load_document("30-conclusao-referencias.md")
    story = []
    for heading, content in sections:
        story.append(Paragraph(heading, STYLES["heading"]))
        items = content if isinstance(content, list) else [content]
        for item in items:
            if isinstance(item, tuple) and item and item[0] == "bullet":
                story.append(Paragraph("• " + item[1], STYLES["body"]))
            else:
                story.append(Paragraph(str(item), STYLES["body"]))
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    return stream.getvalue()


# Ordem conforme a seção 16 do enunciado, preservando os PDFs temáticos.
# A sequência dos casos de uso fica junto das especificações; os modelos
# estruturais e comportamentais aparecem em blocos próprios.
SECTIONS = [
    ("Contexto, problema, escopo e premissas", [
        "02-visao-escopo.pdf", "08-diagrama-contexto.pdf", "01-proposta-solucao.pdf",
    ]),
    ("Stakeholders, atores, requisitos e regras", [
        "03-glossario-atores.pdf", "04-requisitos.pdf", "05-regras-negocio.pdf",
        "06-historias-aceite.pdf",
    ]),
    ("Casos de uso e especificações textuais", [
        "09-diagrama-casos-uso.pdf", "07-especificacoes-casos-uso.pdf",
    ]),
    ("Modelo de domínio e diagramas estruturais", [
        "10-diagrama-classes.pdf", "11-diagrama-objetos.pdf",
    ]),
    ("Diagramas comportamentais e justificativas", [
        "12-sequencia-autenticacao.pdf", "13-sequencia-agendamento.pdf",
        "14-sequencia-lista-espera.pdf", "15-sequencia-cadastro-cliente.pdf",
        "16-sequencia-gerenciar-contas.pdf", "17-diagrama-comunicacao.pdf",
        "18-diagrama-atividades.pdf", "19-maquina-estados.pdf",
    ]),
    ("Arquitetura, pacotes, componentes e implantação", [
        "20-diagrama-pacotes.pdf", "21-diagrama-componentes.pdf",
        "22-diagrama-implantacao.pdf",
    ]),
    ("Persistência, DER, dicionário e mapeamento objeto-relacional", [
        "23-der-logico.pdf", "24-dicionario-mapeamento.pdf",
    ]),
    ("Plano de qualidade e aplicação das normas", ["26-qualidade-normas.pdf"]),
    ("Matriz de rastreabilidade e verificação de consistência", [
        "25-matriz-rastreabilidade.pdf",
    ]),
    ("Autoavaliação do processo e melhorias", ["27-processo-ciclo-vida.pdf"]),
]
# O relatório de participação integra o pacote único do dossiê como anexo.
# O roteiro do pitch permanece em arquivo de apoio à gravação.
ANNEXES = ["28-relatorio-equipe-pitch.pdf", "29-dificuldade-e-decisoes.pdf"]


def locate_pdf(filename: str) -> Path:
    matches = list(PDF_ROOT.rglob(filename))
    matches = [path for path in matches
               if path.resolve() != OUTPUT.resolve()
               and path.parent.resolve() != PDF_ROOT.resolve()]
    if len(matches) != 1:
        raise FileNotFoundError(
            f"Esperado exatamente um PDF chamado {filename}; encontrados: {len(matches)}"
        )
    return matches[0]


def stamp_global_page(page, number: int, show_number: bool = True):
    """Aplica paginação contínua no rodapé, cobrindo números locais de origem."""
    width = float(page.mediabox.width)
    height = float(page.mediabox.height)
    overlay_buffer = BytesIO()
    from reportlab.pdfgen import canvas

    canvas_obj = canvas.Canvas(overlay_buffer, pagesize=(width, height))
    if show_number:
        canvas_obj.setFillColor(colors.white)
        canvas_obj.rect(width - 30 * mm, height - 25 * mm, 12 * mm, 8 * mm, fill=1, stroke=0)
        canvas_obj.setFillColor(MUTED)
        canvas_obj.setFont(FONT, 10)
        canvas_obj.drawRightString(width - 20 * mm, height - 20 * mm, str(number))
    canvas_obj.showPage()
    canvas_obj.save()
    overlay_buffer.seek(0)
    page.merge_page(PdfReader(overlay_buffer).pages[0])
    return page


def main() -> None:
    writer = PdfWriter()
    page_number = 0

    # O sumário é refeito até a quantidade real de páginas pré-textuais estabilizar.
    front_page_count = 8  # capa, rosto, sumário, quatro folhas do glossário e resumo
    front_pdf = None
    for _ in range(4):
        toc_rows = [("Glossário", 4)]
        next_printed_page = front_page_count
        for label, filenames in SECTIONS:
            toc_rows.append((label, next_printed_page))
            next_printed_page += sum(len(PdfReader(str(locate_pdf(name))).pages) for name in filenames)
        closing_pages = len(PdfReader(BytesIO(make_closing())).pages)
        toc_rows.append(("Conclusão, limitações e referências", next_printed_page))
        next_printed_page += closing_pages
        report_pages = len(PdfReader(str(locate_pdf("28-relatorio-equipe-pitch.pdf"))).pages)
        toc_rows.append(("Anexo — relatório de participação", next_printed_page))
        next_printed_page += report_pages
        toc_rows.append(("Anexo — dificuldade, riscos e decisões", next_printed_page))

        front_pdf = PdfReader(BytesIO(gerar_elementos_pre_textuais(FRONT_OUTPUT, toc_rows)))
        if len(front_pdf.pages) == front_page_count:
            break
        front_page_count = len(front_pdf.pages)
    else:
        raise ValueError("A quantidade de páginas pré-textuais não estabilizou após quatro tentativas.")
    for front_index, page in enumerate(front_pdf.pages):
        page_number += 1
        writer.add_page(stamp_global_page(page, front_index, show_number=front_index != 0))

    for _, filenames in SECTIONS:
        for filename in filenames:
            for page in PdfReader(str(locate_pdf(filename))).pages:
                page_number += 1
                writer.add_page(stamp_global_page(page, page_number - 1))

    for page in PdfReader(BytesIO(make_closing())).pages:
        page_number += 1
        writer.add_page(stamp_global_page(page, page_number - 1))

    for filename in ANNEXES:
        for page in PdfReader(str(locate_pdf(filename))).pages:
            page_number += 1
            writer.add_page(stamp_global_page(page, page_number - 1))

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("wb") as output_stream:
        writer.write(output_stream)
    print(f"Dossiê montado: {OUTPUT} ({page_number} páginas)")


if __name__ == "__main__":
    main()

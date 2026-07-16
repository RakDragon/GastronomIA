"""
Servicio de generación de PDF para recetas, utilizando ReportLab.
"""
import base64
import re
from io import BytesIO

from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import Image as RLImage
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer

from src.utils.text_utils import convertir_markdown_a_html, limpiar_texto_para_pdf


def _construir_estilos():
    styles = getSampleStyleSheet()

    header_style = ParagraphStyle(
        "CustomHeader",
        parent=styles["Heading1"],
        fontSize=10,
        textColor=HexColor("#666666"),
        alignment=TA_CENTER,
        spaceAfter=5,
    )

    title_style = ParagraphStyle(
        "CustomTitle",
        parent=styles["Heading1"],
        fontSize=24,
        textColor=HexColor("#000000"),
        alignment=TA_CENTER,
        spaceAfter=20,
        fontName="Helvetica-Bold",
    )

    recipe_title_style = ParagraphStyle(
        "RecipeTitle",
        parent=styles["Heading2"],
        fontSize=18,
        textColor=HexColor("#333333"),
        alignment=TA_CENTER,
        spaceAfter=15,
        fontName="Helvetica-Bold",
    )

    subtitle_style = ParagraphStyle(
        "Subtitle",
        parent=styles["Heading3"],
        fontSize=13,
        textColor=HexColor("#2c3e50"),
        spaceAfter=8,
        spaceBefore=12,
        fontName="Helvetica-Bold",
    )

    normal_style = ParagraphStyle(
        "CustomNormal",
        parent=styles["Normal"],
        fontSize=10,
        spaceAfter=6,
        leading=14,
        alignment=TA_LEFT,
    )

    bullet_style = ParagraphStyle(
        "BulletItem",
        parent=styles["Normal"],
        fontSize=10,
        leftIndent=20,
        firstLineIndent=0,
        spaceAfter=4,
        leading=14,
        bulletIndent=5,
        bulletFontName="Symbol",
        bulletFontSize=8,
    )

    numbered_style = ParagraphStyle(
        "NumberedItem",
        parent=styles["Normal"],
        fontSize=10,
        leftIndent=25,
        firstLineIndent=-15,
        spaceAfter=4,
        leading=14,
    )

    caption_style = ParagraphStyle(
        "Caption",
        parent=styles["Normal"],
        fontSize=9,
        textColor=HexColor("#666666"),
        alignment=TA_CENTER,
        fontName="Helvetica-Oblique",
    )

    return {
        "header": header_style,
        "title": title_style,
        "recipe_title": recipe_title_style,
        "subtitle": subtitle_style,
        "normal": normal_style,
        "bullet": bullet_style,
        "numbered": numbered_style,
        "caption": caption_style,
    }


def _agregar_encabezado(story, styles, receta_data):
    story.append(Paragraph("Esta receta fue hecha usando:", styles["header"]))
    story.append(Paragraph("GastronomIA", styles["title"]))
    story.append(Spacer(1, 0.2 * inch))

    nombre_limpio = limpiar_texto_para_pdf(receta_data["nombre"])
    story.append(Paragraph(nombre_limpio, styles["recipe_title"]))
    story.append(Spacer(1, 0.15 * inch))


def _agregar_imagen(story, styles, receta_data):
    if not receta_data.get("imagen_b64"):
        return
    try:
        img_data = base64.b64decode(receta_data["imagen_b64"])
        temp_img = BytesIO(img_data)
        img = RLImage(temp_img, width=4 * inch, height=3 * inch)
        story.append(img)
        story.append(Spacer(1, 0.1 * inch))
        story.append(Paragraph("Imagen generada por IA", styles["caption"]))
        story.append(Spacer(1, 0.15 * inch))
    except Exception as e:
        print(f"Error al agregar imagen al PDF: {e}")


def _agregar_etiquetas(story, styles, receta_data):
    if not receta_data.get("etiquetas"):
        return
    story.append(Paragraph("<b>Características:</b>", styles["subtitle"]))
    etiquetas_limpias = [limpiar_texto_para_pdf(etq) for etq in receta_data["etiquetas"]]
    etiquetas_texto = " • ".join(etiquetas_limpias)
    story.append(Paragraph(etiquetas_texto, styles["normal"]))
    story.append(Spacer(1, 0.15 * inch))


def _agregar_cuerpo_receta(story, styles, receta_data):
    partes_receta = receta_data["receta"].split("\n", 1)
    cuerpo_receta = partes_receta[1] if len(partes_receta) > 1 else receta_data["receta"]

    for linea in cuerpo_receta.split("\n"):
        linea = linea.strip()

        if not linea:
            story.append(Spacer(1, 0.1 * inch))
            continue

        if linea.startswith("###") or linea.startswith("##"):
            texto_header = linea.replace("#", "").strip()
            texto_header = convertir_markdown_a_html(texto_header)
            story.append(Spacer(1, 0.05 * inch))
            story.append(Paragraph(texto_header, styles["subtitle"]))
        elif linea.startswith("*") and not linea.startswith("**"):
            texto_item = convertir_markdown_a_html(linea[1:].strip())
            story.append(Paragraph(f"• {texto_item}", styles["bullet"]))
        elif linea.startswith("-") and not linea.startswith("--"):
            texto_item = convertir_markdown_a_html(linea[1:].strip())
            story.append(Paragraph(f"• {texto_item}", styles["bullet"]))
        elif re.match(r"^\d+[\.\)]\s", linea):
            texto_item = convertir_markdown_a_html(linea)
            story.append(Paragraph(texto_item, styles["numbered"]))
        else:
            texto_formateado = convertir_markdown_a_html(linea)
            story.append(Paragraph(texto_formateado, styles["normal"]))


def generar_pdf_receta(receta_data: dict) -> bytes:
    """Genera un PDF de la receta usando ReportLab y retorna sus bytes."""
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        rightMargin=72,
        leftMargin=72,
        topMargin=72,
        bottomMargin=18,
    )

    styles = _construir_estilos()
    story = []

    _agregar_encabezado(story, styles, receta_data)
    _agregar_imagen(story, styles, receta_data)
    _agregar_etiquetas(story, styles, receta_data)
    _agregar_cuerpo_receta(story, styles, receta_data)

    doc.build(story)
    pdf_bytes = buffer.getvalue()
    buffer.close()

    return pdf_bytes

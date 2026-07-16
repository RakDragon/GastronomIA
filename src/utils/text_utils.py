"""
Utilidades de procesamiento de texto: generación de HTML de etiquetas,
limpieza de texto para PDF, conversión de Markdown a HTML, extracción del
nombre del platillo y generación de IDs únicos de receta.
"""
import hashlib
import re

# Rango de emojis y símbolos a eliminar para que el texto sea compatible con PDF
_EMOJI_PATTERN = re.compile(
    "["
    "\U0001F1E0-\U0001F1FF"  # banderas (iOS)
    "\U0001F300-\U0001F5FF"  # símbolos & pictogramas
    "\U0001F600-\U0001F64F"  # emoticonos
    "\U0001F680-\U0001F6FF"  # transporte & símbolos de mapas
    "\U0001F700-\U0001F77F"  # símbolos alquímicos
    "\U0001F780-\U0001F7FF"  # símbolos geométricos extendidos
    "\U0001F800-\U0001F8FF"  # flechas suplementarias-C
    "\U0001F900-\U0001F9FF"  # símbolos y pictogramas suplementarios
    "\U0001FA00-\U0001FA6F"  # símbolos extendidos-A
    "\U0001FA70-\U0001FAFF"  # símbolos y pictogramas extendidos-A
    "\U00002600-\U000026FF"  # símbolos misceláneos
    "\U00002700-\U000027BF"  # dingbats
    "\U0001F000-\U0001F02F"  # fichas de Mahjong
    "\U0001F0A0-\U0001F0FF"  # cartas de juego
    "\U00002300-\U000023FF"  # símbolos técnicos misceláneos
    "\U00002B50-\U00002B55"  # estrellas y símbolos
    "\U0000231A-\U0000231B"  # reloj y reloj de arena
    "\U000023E9-\U000023F3"  # símbolos de medios
    "\U000025AA-\U000025AB"  # cuadrados
    "\U000025B6"  # triángulo
    "\U000025C0"  # triángulo invertido
    "\U000025FB-\U000025FE"  # cuadrados y rectángulos
    "\U00002600-\U00002604"  # sol, nube, lluvia
    "\U0000260E"  # teléfono
    "\U00002611"  # casilla marcada
    "\U00002614-\U00002615"  # paraguas, bebida caliente
    "\U0000261D"  # dedo índice
    "\U0000263A"  # cara sonriente
    "\U00002648-\U00002653"  # signos del zodiaco
    "\U0000267B"  # reciclaje
    "\U0000267F"  # símbolo de silla de ruedas
    "\U00002693"  # ancla
    "\U000026A0-\U000026A1"  # advertencia, alto voltaje
    "\U000026AA-\U000026AB"  # círculos
    "\U000026BD-\U000026BE"  # deportes
    "\U000026C4-\U000026C5"  # muñeco de nieve, sol
    "\U000026CE"  # ofiuco
    "\U000026D4"  # no entrada
    "\U000026EA"  # iglesia
    "\U000026F2-\U000026F3"  # fuente, golf
    "\U000026F5"  # velero
    "\U000026FA"  # tienda
    "\U000026FD"  # bomba de gasolina
    "\U00002702"  # tijeras
    "\U00002705"  # marca de verificación
    "\U00002708-\U0000270D"  # avión, sobre, lápiz
    "\U0000270F"  # lápiz
    "\U00002712"  # pluma
    "\U00002714"  # marca pesada
    "\U00002716"  # X pesada
    "\U0000271D"  # cruz latina
    "\U00002721"  # estrella de David
    "\U00002728"  # brillos
    "\U00002733-\U00002734"  # asteriscos
    "\U00002744"  # copo de nieve
    "\U00002747"  # chispa
    "\U0000274C"  # X roja
    "\U0000274E"  # X negativa cuadrada
    "\U00002753-\U00002755"  # signos de interrogación y exclamación
    "\U00002757"  # exclamación pesada
    "\U00002763-\U00002764"  # corazones
    "\U00002795-\U00002797"  # más, menos, división
    "\U000027A1"  # flecha derecha
    "\U000027B0"  # lazo rizado
    "\U000027BF"  # doble lazo rizado
    "\U00002934-\U00002935"  # flechas curvas
    "\U00002B05-\U00002B07"  # flechas
    "\U00002B1B-\U00002B1C"  # cuadrados grandes
    "\U00002B50"  # estrella
    "\U00002B55"  # círculo hueco grande
    "\U00003030"  # guión ondulado
    "\U0000303D"  # parte alternada
    "\U00003297"  # felicidades japonés
    "\U00003299"  # secreto japonés
    "\U0000FE0F"  # variación de emoji
    "\U0000200D"  # unión de ancho cero
    "]+",
    flags=re.UNICODE,
)

_REPLACEMENTS = {
    "•": "-",
    "★": "*",
    "☆": "*",
    "\u2022": "-",
    "\u2013": "-",
    "\u2014": "-",
    "\u2019": "'",
    "\u201c": '"',
    "\u201d": '"',
    "<": "&lt;",
    ">": "&gt;",
    "&": "&amp;",
}


def generar_html_etiquetas(etiquetas: list) -> str:
    """Genera HTML para mostrar etiquetas con colores."""
    colores = ["#E57373", "#FFB74D", "#81C784", "#64B5F6", "#BA68C8", "#4DB6AC", "#F06292", "#7986CB"]
    etiquetas_html = "".join(
        [
            f"<span style='background-color:{colores[i % len(colores)]}; "
            f"color: white; font-weight: bold; padding: 5px 12px; "
            f"border-radius: 15px; margin-right: 7px; margin-bottom: 7px;'>{etq}</span>"
            for i, etq in enumerate(etiquetas)
        ]
    )
    return f"<div style='display:flex; flex-wrap:wrap;'>{etiquetas_html}</div>"


def limpiar_texto_para_pdf(texto: str) -> str:
    """Limpia el texto removiendo caracteres problemáticos (emojis, símbolos) para PDF."""
    texto = _EMOJI_PATTERN.sub("", texto)
    texto = texto.replace("\uFE0F", "").replace("\u200D", "")

    for old, new in _REPLACEMENTS.items():
        texto = texto.replace(old, new)

    texto = "".join(char for char in texto if ord(char) < 0x1F000 or (0x0020 <= ord(char) <= 0x024F))

    return texto


def convertir_markdown_a_html(texto: str) -> str:
    """Convierte formato Markdown básico a HTML compatible con ReportLab."""
    texto = limpiar_texto_para_pdf(texto)

    # Combinaciones de negrita y cursiva primero
    texto = re.sub(r"\*\*\*(.+?)\*\*\*", r"<b><i>\1</i></b>", texto)
    texto = re.sub(r"___(.+?)___", r"<b><i>\1</i></b>", texto)
    texto = re.sub(r"\*\*_(.+?)_\*\*", r"<b><i>\1</i></b>", texto)
    texto = re.sub(r"__\*(.+?)\*__", r"<b><i>\1</i></b>", texto)
    texto = re.sub(r"_\*\*(.+?)\*\*_", r"<i><b>\1</b></i>", texto)
    texto = re.sub(r"\*__(.+?)__\*", r"<i><b>\1</b></i>", texto)

    # Negrita y cursiva individuales
    texto = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", texto)
    texto = re.sub(r"__(.+?)__", r"<b>\1</b>", texto)
    texto = re.sub(r"\*(.+?)\*", r"<i>\1</i>", texto)
    texto = re.sub(r"_(.+?)_", r"<i>\1</i>", texto)
    texto = re.sub(r"`(.+?)`", r'<font face="Courier">\1</font>', texto)

    return texto


def extraer_nombre_platillo(receta: str) -> str:
    """Extrae el nombre del platillo de la primera línea de la receta."""
    primera_linea = receta.split("\n")[0].strip()
    nombre = re.sub(r"[#*_`]", "", primera_linea)
    nombre = re.sub(r"^\d+\.\s*", "", nombre)
    nombre = re.sub(r":$", "", nombre)
    nombre = " ".join(nombre.split())
    return nombre.strip() if nombre else "Receta sin título"


def generar_id_receta(nombre: str, receta: str) -> str:
    """Genera un ID único basado en el nombre y contenido de la receta."""
    contenido = f"{nombre}{receta}"
    return hashlib.md5(contenido.encode()).hexdigest()[:12]

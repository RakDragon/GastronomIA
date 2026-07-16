"""
Vista pública de una receta compartida, accedida mediante el parámetro
de consulta `?id=` en la URL.
"""
import base64
import re

import streamlit as st

from src.services.pdf_service import generar_pdf_receta
from src.utils.text_utils import generar_html_etiquetas


def render_shared_recipe_if_present() -> bool:
    """Si la URL contiene un `id` de receta compartida válido, la renderiza
    y detiene la ejecución del resto de la app. Retorna True si se manejó
    una receta compartida (válida o inválida)."""
    query_params = st.query_params
    receta_id = query_params.get("id")

    if not receta_id:
        return False

    if receta_id not in st.session_state["recetas_compartidas"]:
        st.error("❌ Receta no encontrada o enlace inválido.")
        st.stop()
        return True

    receta_compartida = st.session_state["recetas_compartidas"][receta_id]

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        pdf_bytes = generar_pdf_receta(receta_compartida)
        nombre_archivo = f"{receta_compartida['nombre']}.pdf"
        nombre_archivo = re.sub(r'[<>:"/\\|?*]', "", nombre_archivo)

        st.download_button(
            label="📄 Descargar como PDF",
            data=pdf_bytes,
            file_name=nombre_archivo,
            mime="application/pdf",
            use_container_width=True,
            type="primary",
        )

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(
        "<p style='text-align:center; font-size:18px; margin-bottom:5px;'>Esta receta fue hecha usando:</p>",
        unsafe_allow_html=True,
    )
    st.markdown("<h1 style='text-align:center; margin-top:0px;'>GastronomIA 🍽️</h1>", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(f"<h2 style='text-align:center;'>{receta_compartida['nombre']}</h2>", unsafe_allow_html=True)

    if receta_compartida.get("imagen_b64"):
        st.image(
            base64.b64decode(receta_compartida["imagen_b64"]),
            caption="Imagen generada por IA",
            use_container_width=True,
        )

    if receta_compartida.get("etiquetas"):
        st.markdown("<h5>Características:</h5>", unsafe_allow_html=True)
        st.markdown(generar_html_etiquetas(receta_compartida["etiquetas"]), unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

    partes_receta = receta_compartida["receta"].split("\n", 1)
    cuerpo_receta = partes_receta[1] if len(partes_receta) > 1 else receta_compartida["receta"]
    st.markdown(cuerpo_receta)

    st.stop()
    return True

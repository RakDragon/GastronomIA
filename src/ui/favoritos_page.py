"""
Página "Platillos Favoritos": listado, eliminación y compartición de
recetas guardadas por el usuario.
"""
import base64

import streamlit as st

from src.data.storage import guardar_favoritos
from src.ui.modals import render_compartir_modal
from src.utils.sharing import crear_enlace_compartible
from src.utils.text_utils import generar_html_etiquetas


def render_favoritos_page() -> None:
    st.header("Tus Platillos Guardados")

    if not st.session_state["favoritos"]:
        st.info("Aún no has guardado ninguna receta. ¡Genera una y guárdala con el botón del corazón! ❤️")
        return

    render_compartir_modal(dialog_key="favoritos")

    for i, fav in enumerate(st.session_state["favoritos"]):
        with st.expander(fav["nombre"]):
            col_del, col_share_fav = st.columns(2)
            with col_del:
                if st.button("Eliminar 🗑️", key=f"del_{i}", use_container_width=True):
                    st.session_state["favoritos"].pop(i)
                    guardar_favoritos()
                    st.rerun()
            with col_share_fav:
                if st.button("Compartir Receta 🔃", key=f"share_{i}", use_container_width=True):
                    st.session_state["receta_data_actual"] = fav
                    enlace = crear_enlace_compartible(fav)
                    st.session_state["enlace_compartir"] = enlace
                    st.session_state["mostrar_modal_compartir"] = True
                    st.rerun()

            if fav.get("imagen_b64"):
                st.image(base64.b64decode(fav["imagen_b64"]), caption="Imagen generada por IA")
            if fav.get("etiquetas"):
                st.markdown("<h2>Características:</h2>", unsafe_allow_html=True)
                st.markdown(generar_html_etiquetas(fav["etiquetas"]), unsafe_allow_html=True)
                st.markdown("<br>", unsafe_allow_html=True)

            partes_receta_fav = fav["receta"].split("\n", 1)
            cuerpo_receta_fav = partes_receta_fav[1] if len(partes_receta_fav) > 1 else ""
            st.markdown(cuerpo_receta_fav)

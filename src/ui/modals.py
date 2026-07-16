"""
Modales reutilizables de la aplicación: modal de error y modal para
compartir una receta (enlace + descarga en PDF).
"""
import re

import streamlit as st

from src.services.pdf_service import generar_pdf_receta


def render_error_modal() -> None:
    """Muestra el modal de error si existe un mensaje pendiente en el estado."""
    if not st.session_state.get("modal_error"):
        return

    @st.dialog("¡Ups! GastronomIA no pudo ayudarte con eso.😥")
    def _show_error_dialog():
        st.markdown(st.session_state["modal_error"])
        if st.button("Entendido", type="primary", use_container_width=True):
            st.session_state["modal_error"] = None
            st.rerun()

    _show_error_dialog()


def render_compartir_modal(dialog_key: str = "compartir") -> None:
    """Muestra el modal para compartir una receta (enlace + PDF)."""
    if not st.session_state.get("mostrar_modal_compartir"):
        return

    @st.dialog("¡Comparte tu receta! 🍽️")
    def _show_compartir_dialog():
        st.markdown("**Tu enlace para compartir:**")
        st.code(st.session_state["enlace_compartir"], language=None)
        st.info("💡 Copia este enlace y compártelo con quien quieras.")

        col_pdf, col_cerrar = st.columns(2)
        with col_pdf:
            if st.session_state.get("receta_data_actual"):
                pdf_bytes = generar_pdf_receta(st.session_state["receta_data_actual"])
                nombre_archivo = f"{st.session_state['receta_data_actual']['nombre']}.pdf"
                nombre_archivo = re.sub(r'[<>:"/\\|?*]', "", nombre_archivo)

                st.download_button(
                    label="📄 Descargar como PDF",
                    data=pdf_bytes,
                    file_name=nombre_archivo,
                    mime="application/pdf",
                    use_container_width=True,
                    type="secondary",
                    key=f"download_pdf_{dialog_key}",
                )
        with col_cerrar:
            if st.button("Cerrar", type="primary", use_container_width=True, key=f"cerrar_{dialog_key}"):
                st.session_state["mostrar_modal_compartir"] = False
                st.rerun()

    _show_compartir_dialog()

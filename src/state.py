"""
Inicialización del estado de sesión (st.session_state) de la aplicación.
"""
import streamlit as st

from src.data.storage import cargar_datos


def inicializar_estado() -> None:
    """Inicializa todas las claves necesarias en st.session_state."""
    if "favoritos" not in st.session_state:
        fav, perfil, comp, hist = cargar_datos()
        st.session_state["favoritos"] = fav
        st.session_state["perfil_salud"] = perfil
        st.session_state["recetas_compartidas"] = comp
        st.session_state["historial_chats"] = hist

    defaults = {
        "chat_actual_id": None,
        "pagina_actual": 0,
        "modal_error": None,
        "mostrar_modal_compartir": False,
        "enlace_compartir": "",
        "receta_data_actual": None,
        "renombrar_chat_id": None,
        "menu_abierto": None,
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def mostrar_error_modal(mensaje: str) -> None:
    """Registra un mensaje de error para ser mostrado en el modal correspondiente."""
    st.session_state["modal_error"] = mensaje

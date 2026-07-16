"""
Barra lateral: selección de sección y gestión del historial de recetas (chats).
"""
import streamlit as st

from src.data.chat_manager import cargar_chat, eliminar_chat, renombrar_chat

_CHAT_LIST_CSS = """
    <style>
    .chat-history-list button p {
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
        text-align: left;
        width: 100%;
    }
    </style>
"""


def render_sidebar() -> str:
    """Renderiza la barra lateral y retorna la opción de menú seleccionada."""
    with st.sidebar:
        st.header("Opciones")
        opcion_menu = st.radio("Menú", ["Generar Receta", "Platillos Favoritos", "Perfil de Salud"])

        st.divider()
        st.subheader("📜 Historial de Recetas")
        st.markdown(_CHAT_LIST_CSS, unsafe_allow_html=True)

        chats_ordenados = sorted(
            st.session_state["historial_chats"].items(),
            key=lambda x: x[1]["fecha_creacion"],
            reverse=True,
        )

        if not chats_ordenados:
            st.info("No hay chats en el historial")
        else:
            st.markdown('<div class="chat-history-list">', unsafe_allow_html=True)

            for chat_id, chat_data in chats_ordenados:
                col_nombre, col_menu = st.columns([4, 1])

                with col_nombre:
                    if st.button(chat_data["nombre"], key=f"chat_{chat_id}", use_container_width=True):
                        cargar_chat(chat_id)
                        st.rerun()

                with col_menu:
                    if st.button("⋮", key=f"menu_{chat_id}"):
                        st.session_state["menu_abierto"] = chat_id

                if st.session_state.get("menu_abierto") == chat_id:
                    col_ren, col_del = st.columns(2)
                    with col_ren:
                        if st.button("✍️", key=f"ren_{chat_id}", help="Renombrar"):
                            st.session_state["renombrar_chat_id"] = chat_id
                            st.session_state["menu_abierto"] = None
                            st.rerun()
                    with col_del:
                        if st.button("🗑️", key=f"del_{chat_id}", help="Eliminar"):
                            eliminar_chat(chat_id)
                            st.session_state["menu_abierto"] = None
                            st.rerun()

            st.markdown("</div>", unsafe_allow_html=True)

    return opcion_menu


def render_renombrar_chat_modal() -> None:
    """Muestra el modal para renombrar un chat, si corresponde."""
    if not st.session_state.get("renombrar_chat_id"):
        return

    @st.dialog("Renombrar Chat")
    def _show_rename_dialog():
        chat_id = st.session_state["renombrar_chat_id"]
        nombre_actual = st.session_state["historial_chats"][chat_id]["nombre"]

        nuevo_nombre = st.text_input("Nuevo nombre:", value=nombre_actual)

        col1, col2 = st.columns(2)
        with col1:
            if st.button("Guardar", type="primary", use_container_width=True):
                if nuevo_nombre.strip():
                    renombrar_chat(chat_id, nuevo_nombre.strip())
                    st.session_state["renombrar_chat_id"] = None
                    st.rerun()
        with col2:
            if st.button("Cancelar", use_container_width=True):
                st.session_state["renombrar_chat_id"] = None
                st.rerun()

    _show_rename_dialog()

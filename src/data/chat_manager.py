"""
Gestión del historial de chats: creación, navegación, renombrado y eliminación.
"""
import hashlib
from datetime import datetime

import streamlit as st

from src.data.storage import guardar_historial_chats
from src.utils.text_utils import extraer_nombre_platillo


def crear_nuevo_chat() -> str:
    """Crea un nuevo chat y lo establece como activo."""
    chat_id = hashlib.md5(f"{datetime.now().isoformat()}".encode()).hexdigest()[:12]
    st.session_state["chat_actual_id"] = chat_id
    st.session_state["pagina_actual"] = 0
    st.session_state["historial_chats"][chat_id] = {
        "nombre": "Nueva Receta",
        "fecha_creacion": datetime.now().isoformat(),
        "paginas": [],
    }
    guardar_historial_chats()
    return chat_id


def agregar_pagina_a_chat(
    ingredientes_input, tipo_comida, tipo_dieta, receta, etiquetas, imagen_b64, sugerencias
) -> None:
    """Agrega una nueva página al chat actual."""
    chat_id = st.session_state["chat_actual_id"]
    chat = st.session_state["historial_chats"][chat_id]

    num_pagina = len(chat["paginas"]) + 1

    if num_pagina == 1:
        chat["nombre"] = extraer_nombre_platillo(receta)

    nueva_pagina = {
        "num_pagina": num_pagina,
        "ingredientes_input": ingredientes_input,
        "tipo_comida": tipo_comida,
        "tipo_dieta": tipo_dieta,
        "receta": receta,
        "etiquetas": etiquetas,
        "imagen_b64": imagen_b64,
        "sugerencias": sugerencias,
    }

    chat["paginas"].append(nueva_pagina)
    st.session_state["pagina_actual"] = num_pagina
    guardar_historial_chats()


def cargar_chat(chat_id: str) -> None:
    """Carga un chat del historial."""
    st.session_state["chat_actual_id"] = chat_id
    chat = st.session_state["historial_chats"][chat_id]
    if chat["paginas"]:
        st.session_state["pagina_actual"] = len(chat["paginas"])
    else:
        st.session_state["pagina_actual"] = 0


def renombrar_chat(chat_id: str, nuevo_nombre: str) -> None:
    """Renombra un chat del historial."""
    st.session_state["historial_chats"][chat_id]["nombre"] = nuevo_nombre
    guardar_historial_chats()


def eliminar_chat(chat_id: str) -> None:
    """Elimina un chat del historial."""
    del st.session_state["historial_chats"][chat_id]
    if st.session_state.get("chat_actual_id") == chat_id:
        st.session_state["chat_actual_id"] = None
        st.session_state["pagina_actual"] = 0
    guardar_historial_chats()


def obtener_pagina_actual():
    """Obtiene los datos de la página actual del chat activo."""
    chat_id = st.session_state.get("chat_actual_id")
    num_pagina = st.session_state.get("pagina_actual", 0)

    if not chat_id or chat_id not in st.session_state["historial_chats"]:
        return None

    chat = st.session_state["historial_chats"][chat_id]
    if num_pagina == 0 or num_pagina > len(chat["paginas"]):
        return None

    return chat["paginas"][num_pagina - 1]

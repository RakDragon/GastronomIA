"""
Generación de enlaces compartibles para recetas.
"""
import re
from urllib.parse import urlencode

import streamlit as st

from src.config import BASE_URL
from src.data.storage import guardar_recetas_compartidas
from src.utils.text_utils import generar_id_receta


def crear_enlace_compartible(receta_data: dict) -> str:
    """Crea un enlace compartible para una receta y la registra en el store."""
    receta_id = generar_id_receta(receta_data["nombre"], receta_data["receta"])

    st.session_state["recetas_compartidas"][receta_id] = receta_data
    guardar_recetas_compartidas()

    nombre_url = receta_data["nombre"].replace(" ", "-").lower()
    nombre_url = re.sub(r"[^a-z0-9\-_]", "", nombre_url)

    params = {
        "app": "gastronomia",
        "receta": nombre_url,
        "id": receta_id,
    }
    return f"{BASE_URL}?{urlencode(params)}"

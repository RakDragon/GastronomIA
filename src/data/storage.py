"""
Funciones de carga y guardado de los datos persistentes de la aplicación
(favoritos, perfil de salud, recetas compartidas e historial de chats).
"""
import json
import os

import streamlit as st

from src.config import (
    DATA_DIR,
    FAVORITOS_PATH,
    HISTORIAL_CHATS_PATH,
    PERFIL_SALUD_PATH,
    RECETAS_COMPARTIDAS_PATH,
)

PERFIL_SALUD_DEFAULT = {
    "ingredientes_a_evitar": "",
    "edad": "No especificado",
    "sexo": "Prefiero no decir",
    "objetivo_salud": [],
    "condiciones_medicas": [],
    "alergias_intolerancias": [],
    "nivel_actividad": "No especificado",
    "nivel_calorias": "No especificar",
    "prioridades_nutricionales": [],
}


def _asegurar_directorio_datos() -> None:
    os.makedirs(DATA_DIR, exist_ok=True)


def cargar_datos():
    """Carga favoritos, perfil de salud, recetas compartidas e historial de chats desde disco."""
    _asegurar_directorio_datos()

    try:
        with open(FAVORITOS_PATH, "r", encoding="utf-8") as f:
            favoritos = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        favoritos = []

    try:
        with open(PERFIL_SALUD_PATH, "r", encoding="utf-8") as f:
            perfil_salud = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        perfil_salud = dict(PERFIL_SALUD_DEFAULT)

    try:
        with open(RECETAS_COMPARTIDAS_PATH, "r", encoding="utf-8") as f:
            recetas_compartidas = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        recetas_compartidas = {}

    try:
        with open(HISTORIAL_CHATS_PATH, "r", encoding="utf-8") as f:
            historial_chats = json.load(f)
            if not isinstance(historial_chats, dict):
                historial_chats = {}
    except (FileNotFoundError, json.JSONDecodeError):
        historial_chats = {}

    return favoritos, perfil_salud, recetas_compartidas, historial_chats


def guardar_favoritos() -> None:
    _asegurar_directorio_datos()
    with open(FAVORITOS_PATH, "w", encoding="utf-8") as f:
        json.dump(st.session_state["favoritos"], f, ensure_ascii=False, indent=4)


def guardar_perfil_salud() -> None:
    _asegurar_directorio_datos()
    with open(PERFIL_SALUD_PATH, "w", encoding="utf-8") as f:
        json.dump(st.session_state["perfil_salud"], f, ensure_ascii=False, indent=4)


def guardar_recetas_compartidas() -> None:
    _asegurar_directorio_datos()
    with open(RECETAS_COMPARTIDAS_PATH, "w", encoding="utf-8") as f:
        json.dump(st.session_state["recetas_compartidas"], f, ensure_ascii=False, indent=4)


def guardar_historial_chats() -> None:
    _asegurar_directorio_datos()
    with open(HISTORIAL_CHATS_PATH, "w", encoding="utf-8") as f:
        json.dump(st.session_state["historial_chats"], f, ensure_ascii=False, indent=4)

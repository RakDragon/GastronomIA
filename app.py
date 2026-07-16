"""
GastronomIA — Generador de recetas personalizadas con IA.

Punto de entrada de la aplicación Streamlit. Ejecutar con:
    streamlit run app.py
"""
import streamlit as st

# Importamos el cliente para asegurar que el módulo 'config' se ejecute e inicialice todo
from src.config import client
from src.state import inicializar_estado
from src.ui.favoritos_page import render_favoritos_page
from src.ui.generar_receta_page import render_generar_receta_page
from src.ui.perfil_salud_page import render_perfil_salud_page
from src.ui.shared_recipe_view import render_shared_recipe_if_present
from src.ui.sidebar import render_renombrar_chat_modal, render_sidebar


def main() -> None:
    # Quitamos la llamada a configurar_google_genai() ya que el cliente se autoconfigura al importarse
    inicializar_estado()

    # Si la URL corresponde a una receta compartida, mostrarla y detener la app.
    if render_shared_recipe_if_present():
        return

    st.set_page_config(layout="wide")

    opcion_menu = render_sidebar()
    render_renombrar_chat_modal()

    if opcion_menu == "Perfil de Salud":
        render_perfil_salud_page()
    elif opcion_menu == "Generar Receta":
        render_generar_receta_page()
    elif opcion_menu == "Platillos Favoritos":
        render_favoritos_page()


if __name__ == "__main__":
    main()
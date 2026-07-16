"""
Página "Generar Receta": formulario de petición, generación con IA,
visualización de la receta, favoritos, compartir y sugerencias alternativas.
"""
import base64
import time

import streamlit as st

from src.data.chat_manager import agregar_pagina_a_chat, crear_nuevo_chat, obtener_pagina_actual
from src.data.storage import guardar_favoritos
from src.services.ai_service import (
    analizar_prompt_con_IA,
    obtener_etiquetas,
    obtener_receta,
    obtener_sugerencias_alternativas,
)
from src.services.image_service import obtener_imagen_con_huggingface
from src.state import mostrar_error_modal
from src.ui.modals import render_compartir_modal, render_error_modal
from src.utils.sharing import crear_enlace_compartible
from src.utils.text_utils import extraer_nombre_platillo, generar_html_etiquetas


def _render_boton_nueva_receta() -> None:
    st.markdown(
        """
        <style>
        .btn-nueva-receta {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 50px;
            height: 50px;
            border-radius: 50%;
            background-color: #FF4B4B;
            color: white;
            font-size: 24px;
            border: none;
            cursor: pointer;
            transition: all 0.3s;
        }
        .btn-nueva-receta:hover {
            background-color: #FF6B6B;
            transform: scale(1.1);
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
    if st.button("🍽️", key="btn_nueva_receta", help="Nueva Receta"):
        crear_nuevo_chat()
        st.rerun()


def _procesar_generacion_receta(ingredientes_usuario, tipo_comida, tipo_dieta, generar_imagen_opcion) -> None:
    if not ingredientes_usuario.strip():
        mostrar_error_modal("⚠️ Por favor, ingresa al menos un ingrediente o petición.")
        return

    chat_id = st.session_state.get("chat_actual_id")
    if chat_id and chat_id in st.session_state["historial_chats"]:
        num_paginas = len(st.session_state["historial_chats"][chat_id]["paginas"])
        if num_paginas >= 10:
            mostrar_error_modal(
                "❌ **Límite alcanzado**\n\nHas generado el máximo de 10 recetas en este chat.\n\n"
                "💡 **Sugerencia:** Crea un nuevo chat para seguir generando recetas."
            )
            st.rerun()

    if not st.session_state.get("chat_actual_id"):
        crear_nuevo_chat()

    perfil = st.session_state["perfil_salud"]

    with st.spinner("Analizando tu petición..."):
        estado, motivo, _ = analizar_prompt_con_IA(ingredientes_usuario, perfil, verificar_ingredientes=False)

    if estado == "rechazado":
        mostrar_error_modal(f"❌ **Petición rechazada**\n\n{motivo}")
        return

    with st.spinner("Verificando ingredientes a evitar..."):
        estado_ing, motivo_ing, _ = analizar_prompt_con_IA(ingredientes_usuario, perfil, verificar_ingredientes=True)

    if estado_ing == "rechazado":
        mostrar_error_modal(
            f"⚠️ **Ingredientes no permitidos detectados**\n\n{motivo_ing}\n\n"
            "💡 **Sugerencia:** Modifica tu petición o cambia tus preferencias de alergias."
        )
        return

    with st.spinner("Generando tu receta personalizada..."):
        receta_generada, error_receta = obtener_receta(ingredientes_usuario, tipo_comida, tipo_dieta, perfil)

    if error_receta:
        mostrar_error_modal(
            f"🔴 **Error de API**\n\n{error_receta}\n\n💡 **Sugerencia:** Intenta de nuevo en unos momentos."
        )
        return

    if not receta_generada:
        return

    with st.spinner("Generando etiquetas..."):
        etiquetas, error_etiquetas = obtener_etiquetas(receta_generada)
    if error_etiquetas:
        etiquetas = []

    imagen_b64 = None
    if generar_imagen_opcion == "Generar imagen":
        with st.spinner("Generando imagen..."):
            imagen_generada, error_imagen = obtener_imagen_con_huggingface(receta_generada)
        if not error_imagen and imagen_generada:
            imagen_b64 = base64.b64encode(imagen_generada).decode()

    with st.spinner("Generando sugerencias alternativas..."):
        sugerencias, error_sugerencias = obtener_sugerencias_alternativas(ingredientes_usuario, perfil)
    if error_sugerencias:
        sugerencias = []

    agregar_pagina_a_chat(
        ingredientes_usuario,
        tipo_comida,
        tipo_dieta,
        receta_generada,
        etiquetas,
        imagen_b64,
        sugerencias,
    )
    st.rerun()


def _render_navegacion_paginas(pagina_actual_data) -> None:
    chat_id = st.session_state["chat_actual_id"]
    chat = st.session_state["historial_chats"][chat_id]
    num_paginas = len(chat["paginas"])

    if num_paginas > 1:
        cols = st.columns(min(num_paginas, 10))
        for i in range(num_paginas):
            with cols[i]:
                if st.button(
                    f"R{i + 1}",
                    key=f"pagina_{i + 1}",
                    use_container_width=True,
                    type="primary" if st.session_state["pagina_actual"] == i + 1 else "secondary",
                ):
                    st.session_state["pagina_actual"] = i + 1
                    st.rerun()


def _render_receta_actual(pagina_actual_data) -> None:
    st.divider()
    _render_navegacion_paginas(pagina_actual_data)

    st.subheader("Tu Receta Personalizada:")

    nombre_platillo_limpio = extraer_nombre_platillo(pagina_actual_data["receta"])
    st.markdown(f"<h3 style='text-align:center;'>{nombre_platillo_limpio}</h3>", unsafe_allow_html=True)

    col_fav, col_share = st.columns(2)
    with col_fav:
        receta_en_favoritos = any(
            fav["nombre"] == nombre_platillo_limpio for fav in st.session_state["favoritos"]
        )
        texto_boton = "💔 Eliminar de Favoritos" if receta_en_favoritos else "❤️ Guardar en Favoritos"

        if st.button(texto_boton, use_container_width=True, key="btn_guardar_favorito"):
            if receta_en_favoritos:
                st.session_state["favoritos"] = [
                    fav for fav in st.session_state["favoritos"] if fav["nombre"] != nombre_platillo_limpio
                ]
                guardar_favoritos()
                st.rerun()
            else:
                favorito_nuevo = {
                    "nombre": nombre_platillo_limpio,
                    "receta": pagina_actual_data["receta"],
                    "etiquetas": pagina_actual_data.get("etiquetas", []),
                    "imagen_b64": pagina_actual_data.get("imagen_b64"),
                }
                st.session_state["favoritos"].insert(0, favorito_nuevo)
                guardar_favoritos()
                st.balloons()
                time.sleep(1.7)
                st.rerun()

    with col_share:
        if st.button("Compartir Receta 🔃", use_container_width=True):
            receta_data = {
                "nombre": nombre_platillo_limpio,
                "receta": pagina_actual_data["receta"],
                "etiquetas": pagina_actual_data.get("etiquetas", []),
                "imagen_b64": pagina_actual_data.get("imagen_b64"),
            }
            st.session_state["receta_data_actual"] = receta_data
            enlace = crear_enlace_compartible(receta_data)
            st.session_state["enlace_compartir"] = enlace
            st.session_state["mostrar_modal_compartir"] = True
            st.rerun()

    etiquetas = pagina_actual_data.get("etiquetas", [])
    if etiquetas:
        st.markdown("<h5>Características de la receta:</h5>", unsafe_allow_html=True)
        st.markdown(generar_html_etiquetas(etiquetas), unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

    if pagina_actual_data.get("imagen_b64"):
        st.image(
            base64.b64decode(pagina_actual_data["imagen_b64"]),
            caption="Imagen generada por IA",
            use_container_width=True,
        )

    partes_receta = pagina_actual_data["receta"].split("\n", 1)
    cuerpo_receta = partes_receta[1] if len(partes_receta) > 1 else pagina_actual_data["receta"]
    st.markdown(cuerpo_receta)

    sugerencias = pagina_actual_data.get("sugerencias", [])
    if sugerencias:
        st.divider()
        st.markdown("### 💡 Sugerencias alternativas")

        cols_sug = st.columns(len(sugerencias))
        for i, sugerencia in enumerate(sugerencias):
            with cols_sug[i]:
                if st.button(sugerencia, key=f"sug_{i}", use_container_width=True):
                    st.session_state["sugerencia_seleccionada"] = sugerencia
                    st.markdown(
                        "<script>window.scrollTo({top: 0, behavior: 'smooth'});</script>",
                        unsafe_allow_html=True,
                    )
                    st.rerun()


def render_generar_receta_page() -> None:
    st.markdown("<h1 style='text-align:center;'>GastronomIA🍽️</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align:center;'>Generador de Recetas con IA⚡</h3>", unsafe_allow_html=True)
    st.markdown(
        "<h4 style='text-align:center;'>¡Ingresa tus ingredientes o lo que quieras preparar!</h4>",
        unsafe_allow_html=True,
    )

    # Si se seleccionó una sugerencia, actualizar el input antes de instanciar el widget
    if "sugerencia_seleccionada" in st.session_state:
        st.session_state["input_ingredientes"] = st.session_state["sugerencia_seleccionada"]
        del st.session_state["sugerencia_seleccionada"]

    ingredientes_usuario = st.text_input(
        "Ingredientes o petición...",
        placeholder="Ej: Pollo con verduras o Platillo para el dolor de panza",
        label_visibility="collapsed",
        key="input_ingredientes",
    )

    col1, col2, col3 = st.columns(3)
    with col1:
        tipo_comida = st.selectbox(
            "Tipo de comida", ["Cualquiera", "Desayuno", "Almuerzo", "Cena", "Snack"], key="select_tipo_comida"
        )
    with col2:
        tipo_dieta = st.selectbox(
            "Tipo de dieta", ["Cualquiera", "Vegetariana", "Vegana", "Sin Gluten"], key="select_tipo_dieta"
        )
    with col3:
        generar_imagen_opcion = st.selectbox(
            "Generar imagen del Platillo", ["Generar imagen", "No generar imagen"], key="select_imagen"
        )

    pagina_actual_data = obtener_pagina_actual()
    hay_recetas = pagina_actual_data is not None

    if hay_recetas:
        col_nueva, col_generar, _ = st.columns([0.5, 2, 2.5])
        with col_nueva:
            _render_boton_nueva_receta()
        with col_generar:
            generar_receta_btn = st.button(
                "Generar Receta", type="primary", use_container_width=True, key="btn_generar"
            )
    else:
        _, btn_col, _ = st.columns([2, 1, 2])
        with btn_col:
            generar_receta_btn = st.button(
                "Generar Receta", type="primary", use_container_width=True, key="btn_generar"
            )

    if generar_receta_btn:
        _procesar_generacion_receta(ingredientes_usuario, tipo_comida, tipo_dieta, generar_imagen_opcion)

    render_error_modal()
    render_compartir_modal(dialog_key="generar_receta")

    if pagina_actual_data:
        _render_receta_actual(pagina_actual_data)

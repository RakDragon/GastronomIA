"""
Página "Perfil de Salud": formulario de datos del usuario y resumen.
"""
import streamlit as st

from src.data.storage import PERFIL_SALUD_DEFAULT, guardar_perfil_salud
from src.utils.validators import validar_ingredientes, validar_perfil_completo


def render_perfil_salud_page() -> None:
    st.markdown("<h1 style='text-align:center;'>⚕️ Perfil de Salud</h1>", unsafe_allow_html=True)
    st.markdown(
        "<p style='text-align:center;'>Completa tu información para recibir recetas personalizadas</p>",
        unsafe_allow_html=True,
    )
    st.divider()

    with st.form("form_perfil_salud"):
        st.subheader("🍴 Ingredientes y Alergias")
        ingredientes_evitar = st.text_area(
            "Ingredientes a evitar (separados por coma)",
            value=st.session_state["perfil_salud"].get("ingredientes_a_evitar", ""),
            placeholder="Ej: cebolla, ajo, picante",
            help="Lista ingredientes que prefieres no consumir por gusto personal",
        )

        alergias = st.multiselect(
            "Alergias e Intolerancias",
            options=["Gluten (Celíaco)", "Lactosa", "Frutos secos", "Mariscos", "Huevo", "Soya", "Pescado"],
            default=st.session_state["perfil_salud"].get("alergias_intolerancias", []),
            help="Selecciona todas las alergias o intolerancias que tengas",
        )

        st.divider()
        st.subheader("👤 Información Básica")

        col1, col2 = st.columns(2)
        with col1:
            opciones_edad = ["No especificado", "18-25 años", "26-35 años", "36-45 años", "46-60 años", "60+ años"]
            edad = st.selectbox(
                "Rango de edad",
                options=opciones_edad,
                index=opciones_edad.index(st.session_state["perfil_salud"].get("edad", "No especificado")),
            )

        with col2:
            opciones_sexo = ["Prefiero no decir", "Masculino", "Femenino", "Otro"]
            sexo = st.selectbox(
                "Sexo",
                options=opciones_sexo,
                index=opciones_sexo.index(st.session_state["perfil_salud"].get("sexo", "Prefiero no decir")),
            )

        objetivo_salud = st.multiselect(
            "Objetivos de salud",
            options=[
                "Mantener peso actual",
                "Perder peso",
                "Ganar peso/masa muscular",
                "Mejorar energía",
                "Mejorar digestión",
                "Control de glucosa",
                "Salud cardiovascular",
                "Fortalecer sistema inmune",
            ],
            default=st.session_state["perfil_salud"].get("objetivo_salud", []),
            help="Selecciona uno o varios objetivos",
        )

        st.divider()
        st.subheader("🏥 Condiciones Médicas")

        condiciones_medicas = st.multiselect(
            "Selecciona las condiciones que apliquen",
            options=[
                "Diabetes tipo 1",
                "Diabetes tipo 2",
                "Hipertensión",
                "Colesterol alto",
                "Enfermedades cardíacas",
                "Problemas digestivos (SII, gastritis, reflujo)",
                "Problemas renales",
                "Problemas hepáticos",
                "Anemia",
                "Hipotiroidismo",
                "Hipertiroidismo",
                "Ninguna",
            ],
            default=st.session_state["perfil_salud"].get("condiciones_medicas", []),
            help="Esta información nos ayuda a sugerir recetas más seguras para ti",
        )

        st.divider()
        st.subheader("💪 Actividad Física")

        nivel_actividad = st.select_slider(
            "Nivel de actividad física",
            options=[
                "No especificado",
                "Sedentario (poco o ningún ejercicio)",
                "Ligeramente activo (1-3 días/semana)",
                "Moderadamente activo (3-5 días/semana)",
                "Muy activo (6-7 días/semana)",
                "Atleta (entrenamiento intenso diario)",
            ],
            value=st.session_state["perfil_salud"].get("nivel_actividad", "No especificado"),
        )

        st.divider()
        st.subheader("🍎 Preferencias Nutricionales")

        opciones_calorias = [
            "No especificar",
            "Muy bajo (<1500 kcal)",
            "Bajo (1500-1800 kcal)",
            "Moderado (1800-2200 kcal)",
            "Alto (2200-2800 kcal)",
            "Muy alto (>2800 kcal)",
        ]
        nivel_calorias = st.selectbox(
            "Nivel calórico aproximado",
            options=opciones_calorias,
            index=opciones_calorias.index(st.session_state["perfil_salud"].get("nivel_calorias", "No especificar")),
            help="Selecciona el nivel calórico que mejor se adapte a tus necesidades",
        )

        prioridades_nutricionales = st.multiselect(
            "Prioridades nutricionales",
            options=[
                "Alto en proteínas",
                "Bajo en carbohidratos",
                "Bajo en grasas",
                "Alto en fibra",
                "Bajo en sodio",
                "Bajo en azúcar",
                "Rico en vitaminas y minerales",
                "Alimentos integrales",
            ],
            default=st.session_state["perfil_salud"].get("prioridades_nutricionales", []),
            help="Selecciona las prioridades que quieras que tengan tus recetas",
        )

        st.divider()

        col_submit, col_reset = st.columns([3, 1])
        with col_submit:
            submit_button = st.form_submit_button(
                "💾 Guardar Perfil de Salud", use_container_width=True, type="primary"
            )
        with col_reset:
            reset_button = st.form_submit_button("🔄 Limpiar", use_container_width=True)

        if submit_button:
            valido_ing, msg_ing = validar_ingredientes(ingredientes_evitar)
            if not valido_ing:
                st.error(f"❌ {msg_ing}")
            else:
                nuevo_perfil = {
                    "ingredientes_a_evitar": ingredientes_evitar,
                    "alergias_intolerancias": alergias,
                    "edad": edad,
                    "sexo": sexo,
                    "objetivo_salud": objetivo_salud,
                    "condiciones_medicas": condiciones_medicas,
                    "nivel_actividad": nivel_actividad,
                    "nivel_calorias": nivel_calorias,
                    "prioridades_nutricionales": prioridades_nutricionales,
                }

                valido_perfil, msg_perfil = validar_perfil_completo(nuevo_perfil)
                if not valido_perfil:
                    st.warning(msg_perfil)
                    st.info(
                        "💡 Puedes guardar de todos modos, pero te recomendamos completar más "
                        "información para obtener mejores resultados."
                    )

                st.session_state["perfil_salud"] = nuevo_perfil
                guardar_perfil_salud()
                st.success("✅ ¡Perfil de salud guardado exitosamente!")
                st.balloons()

        if reset_button:
            st.session_state["perfil_salud"] = dict(PERFIL_SALUD_DEFAULT)
            guardar_perfil_salud()
            st.success("✅ Perfil limpiado exitosamente")
            st.rerun()

    st.divider()
    st.subheader("📊 Resumen de tu Perfil")

    perfil = st.session_state["perfil_salud"]

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Edad", perfil.get("edad", "No especificado"))
        st.metric("Nivel de Actividad", perfil.get("nivel_actividad", "No especificado").split("(")[0].strip())

    with col2:
        st.metric("Objetivos", len(perfil.get("objetivo_salud", [])))
        st.metric(
            "Condiciones Médicas",
            len([c for c in perfil.get("condiciones_medicas", []) if c != "Ninguna"]),
        )

    with col3:
        st.metric("Alergias", len(perfil.get("alergias_intolerancias", [])))
        st.metric("Prioridades Nutricionales", len(perfil.get("prioridades_nutricionales", [])))

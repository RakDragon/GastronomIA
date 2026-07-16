"""
Construcción del prompt enriquecido con el perfil de salud del usuario,
utilizado para solicitar la generación de recetas al modelo de IA.
"""


def generar_prompt_con_perfil(ingredientes: str, tipo_comida: str, tipo_dieta: str, perfil_salud: dict) -> str:
    """Genera un prompt enriquecido con el perfil de salud del usuario."""
    prompt_base = "Genera una receta clara y detallada:\n"
    prompt_base += f"- Ingredientes base: {ingredientes}\n"
    prompt_base += f"- Tipo de comida: {tipo_comida}\n"
    prompt_base += f"- Tipo de dieta: {tipo_dieta}\n"

    if perfil_salud.get("ingredientes_a_evitar"):
        prompt_base += f"- Ingredientes a evitar: {perfil_salud['ingredientes_a_evitar']}\n"
    else:
        prompt_base += "- Ingredientes a evitar: ninguno\n"

    if perfil_salud.get("alergias_intolerancias"):
        alergias = ", ".join(perfil_salud["alergias_intolerancias"])
        prompt_base += f"- Alergias/Intolerancias: {alergias}\n"

    prompt_base += "\n**Perfil del usuario:**\n"

    if perfil_salud.get("edad") != "No especificado":
        prompt_base += f"- Edad: {perfil_salud['edad']}\n"

    if perfil_salud.get("objetivo_salud"):
        objetivos = ", ".join(perfil_salud["objetivo_salud"])
        prompt_base += f"- Objetivos de salud: {objetivos}\n"

    if perfil_salud.get("condiciones_medicas"):
        condiciones = ", ".join(perfil_salud["condiciones_medicas"])
        prompt_base += f"- Condiciones médicas: {condiciones}\n"

    if perfil_salud.get("nivel_actividad") != "No especificado":
        prompt_base += f"- Nivel de actividad física: {perfil_salud['nivel_actividad']}\n"

    if perfil_salud.get("nivel_calorias") != "No especificar":
        prompt_base += f"- Nivel calórico deseado: {perfil_salud['nivel_calorias']}\n"

    if perfil_salud.get("prioridades_nutricionales"):
        prioridades = ", ".join(perfil_salud["prioridades_nutricionales"])
        prompt_base += f"- Prioridades nutricionales: {prioridades}\n"

    prompt_base += "\n**IMPORTANTE:** Adapta la receta considerando el perfil de salud del usuario.\n"
    prompt_base += "Si hay condiciones médicas, asegúrate de que la receta sea apropiada y saludable.\n"
    prompt_base += "Ordena la información de una forma jerarquica lógica y clara.\n"
    prompt_base += (
        "ADVERTENCIA: Asegurate de iniciar con el nombre del platillo en la primera línea, "
        "con título en mayúsculas y usando H1. No incluyas emojis.\n"
    )
    prompt_base += "Sin texto introductorio.\n"
    prompt_base += "Usa formato Markdown para títulos, listas y énfasis.\n"
    prompt_base += (
        "ADVERTENCIA: Asegúrate que las secciones siempre estén claramente marcadas con títulos "
        "de tamaño H2. Además, inicia con un solo emoji representativo al principio de cada sección.\n"
    )
    prompt_base += "Agrega una descripción breve del platillo al inicio, con título: Descripción del platillo\n"
    prompt_base += "Como sección, siempre menciona el tiempo estimado de preparación y cocción.\n"
    prompt_base += "Como sección, incluye las herramientas y utensilios necesarios para preparar la receta.\n"
    prompt_base += "Incluye una sección que mencione el valor nutricional de la receta generada.\n"
    prompt_base += (
        "Siempre agrega una sección de recomendación de Chef nutricionista profesional al final de "
        "la receta con consejos (mezcla de consejos de chef profesional y nutrición) relacionados "
        "a la receta generada\n"
    )
    prompt_base += "Termina la receta con un breve mensaje alentador para el usuario, en cursiva y en negrita.\n"

    return prompt_base

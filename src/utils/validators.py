"""
Validaciones de entradas de usuario (perfil de salud, ingredientes, etc.).
"""


def validar_ingredientes(ingredientes_texto: str):
    """Valida que el campo de ingredientes no sea excesivamente largo."""
    if len(ingredientes_texto) > 500:
        return False, "El texto de ingredientes a evitar es demasiado largo (máximo 500 caracteres)"
    return True, ""


def validar_perfil_completo(perfil: dict):
    """Valida que al menos algunos campos básicos del perfil estén completos."""
    campos_vacios = 0
    if perfil.get("edad") == "No especificado":
        campos_vacios += 1
    if perfil.get("nivel_actividad") == "No especificado":
        campos_vacios += 1
    if not perfil.get("objetivo_salud"):
        campos_vacios += 1

    if campos_vacios >= 3:
        return False, "⚠️ Por favor completa al menos algunos datos básicos (edad, nivel de actividad u objetivo de salud)"
    return True, ""

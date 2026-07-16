"""
Servicio de integración con Google Gemini: validación de peticiones del
usuario, generación de recetas, etiquetas y sugerencias alternativas.
"""
import json
import re
from pydantic import BaseModel

# Importamos el cliente centralizado y el nombre del modelo
from src.config import client, GEMINI_MODEL_NAME
from src.services.prompt_service import generar_prompt_con_perfil


# Esquema Pydantic para asegurar que la moderación devuelva JSON estructurado
class AnalisisPeticion(BaseModel):
    estado: str
    motivo: str


def analizar_prompt_con_IA(prompt: str, perfil_salud: dict, verificar_ingredientes: bool = False):
    """Valida si la petición del usuario es apropiada y, opcionalmente, si respeta
    los ingredientes a evitar / alergias del perfil de salud."""
    
    if client is None:
        return "rechazado", "El cliente de IA no está configurado.", "api_error"

    ingredientes_evitar = perfil_salud.get("ingredientes_a_evitar", "")
    alergias = perfil_salud.get("alergias_intolerancias", [])

    if verificar_ingredientes and (ingredientes_evitar or alergias):
        lista_evitar = ingredientes_evitar
        if alergias:
            lista_evitar += ", " + ", ".join(alergias)

        system_instruction = (
            "Eres un asistente de cocina experto. Analiza si el prompt del usuario contiene "
            "ingredientes que están en la lista de ingredientes a evitar o alergias."
            " Si el prompt menciona o sugiere usar algún ingrediente de la lista a evitar, rechaza la petición."
            " Si no menciona ningún ingrediente a evitar, acepta la petición."
        )
        prompt_completo = (
            f"Prompt del usuario: '{prompt}'\n"
            f"Ingredientes que el usuario debe evitar: {lista_evitar}\n\n"
            f"Analiza si el prompt contiene o sugiere alguno de estos ingredientes. "
            f"Responde asignando 'válido' o 'rechazado' al campo 'estado' y detalla la razón en 'motivo'."
        )
    else:
        system_instruction = (
            "Eres un asistente de cocina experto. Analiza el prompt del usuario."
            " Considera válido: ingredientes, deseos de comer, crear recetas en situaciones en las que "
            "el usuario requiera recetas aunque no exprese explícitamente ingredientes u elementos "
            "gastronómicos."
            " Rechaza: peticiones inapropiadas, ilegales, peligrosas o que no estén relacionadas con comida."
        )
        prompt_completo = (
            f"Prompt del usuario: '{prompt}'\n\n"
            f"Responde asignando 'válido' o 'rechazado' al campo 'estado' y detalla la razón en 'motivo'."
        )

    try:
        # Uso del nuevo cliente con soporte nativo de tipos estructurados (Pydantic)
        respuesta = client.models.generate_content(
            model=GEMINI_MODEL_NAME,
            contents=prompt_completo,
            config={
                "system_instruction": system_instruction,
                "response_mime_type": "application/json",
                "response_schema": AnalisisPeticion,
            }
        )
        
        texto_respuesta = respuesta.text.strip()
        if not texto_respuesta:
            return "válido", "Procesando petición", None

        data = json.loads(texto_respuesta)
        estado = data.get("estado", "válido")
        motivo = data.get("motivo", "Petición procesada")

        if estado.lower() in ["valido", "válido", "aceptado", "correcto"]:
            estado = "válido"
        else:
            estado = "rechazado"

        return estado, motivo, None

    except json.JSONDecodeError:
        error_msg = "Error al procesar la respuesta de la IA. Por favor, intenta de nuevo."
        return "rechazado", error_msg, "api_error"
    except Exception as e:
        error_msg = f"Error de conexión con la IA: {str(e)}"
        return "rechazado", error_msg, "api_error"


def obtener_receta(ingredientes: str, tipo_comida: str, tipo_dieta: str, perfil_salud: dict):
    """Genera una receta personalizada usando Gemini."""
    if client is None:
        return None, "El cliente de IA no está configurado."
        
    prompt = generar_prompt_con_perfil(ingredientes, tipo_comida, tipo_dieta, perfil_salud)
    try:
        respuesta = client.models.generate_content(
            model=GEMINI_MODEL_NAME,
            contents=prompt,
            config={
                "system_instruction": "Eres un chef experto y nutricionista. Solo responde preguntas de gastronomía y recetas."
            }
        )
        return respuesta.text.strip(), None
    except Exception as e:
        error_msg = f"Error al generar la receta: {str(e)}"
        print(f"Error en obtener_receta: {e}")
        return None, error_msg


def obtener_etiquetas(receta: str):
    """Genera etiquetas descriptivas breves para una receta."""
    if client is None:
        return [], "El cliente de IA no está configurado."
        
    prompt = (
        f"Analiza esta receta y genera 6 etiquetas breves (máx 3 palabras cada una) "
        f"separadas por comas (sin texto introductorio):\n{receta}"
    )
    try:
        respuesta = client.models.generate_content(
            model=GEMINI_MODEL_NAME,
            contents=prompt
        )
        etiquetas = [e.strip() for e in respuesta.text.split(",") if e.strip()]
        return etiquetas[:6], None
    except Exception as e:
        error_msg = f"Error al generar etiquetas: {str(e)}"
        print(f"Error en obtener_etiquetas: {e}")
        return [], error_msg


def obtener_sugerencias_alternativas(ingredientes_input: str, perfil_salud: dict):
    """Genera sugerencias alternativas de recetas basadas en la petición del usuario."""
    if client is None:
        return [], "El cliente de IA no está configurado."

    contexto_perfil = ""
    if perfil_salud.get("alergias_intolerancias"):
        contexto_perfil += f"Alergias: {', '.join(perfil_salud['alergias_intolerancias'])}. "
    if perfil_salud.get("ingredientes_a_evitar"):
        contexto_perfil += f"Evitar: {perfil_salud['ingredientes_a_evitar']}. "
    if perfil_salud.get("objetivo_salud"):
        contexto_perfil += f"Objetivos: {', '.join(perfil_salud['objetivo_salud'])}. "

    prompt = (
        f"Basándote en esta petición: '{ingredientes_input}' "
        f"y considerando este perfil de salud: {contexto_perfil if contexto_perfil else 'Sin restricciones'}, "
        f"genera exactamente 5 sugerencias alternativas de recetas similares pero diferentes. "
        f"IMPORTANTE: Responde SOLO con los nombres de las recetas separados por comas, sin números, "
        f"sin texto adicional. "
        f"Ejemplo de respuesta correcta: 'Sopa de Lentejas, Crema de Champiñones, Caldo de Pollo, "
        f"Sopa Minestrone, Consomé de Verduras'"
    )

    try:
        respuesta = client.models.generate_content(
            model=GEMINI_MODEL_NAME,
            contents=prompt
        )
        texto = respuesta.text.strip()
        texto = re.sub(r"^\d+[\.\)]\s*", "", texto, flags=re.MULTILINE)
        texto = texto.replace("\n", ",")
        sugerencias = [s.strip() for s in texto.split(",") if s.strip()]
        return sugerencias[:5], None
    except Exception as e:
        error_msg = f"Error al generar sugerencias: {str(e)}"
        print(f"Error en obtener_sugerencias_alternativas: {e}")
        return [], error_msg
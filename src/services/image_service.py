"""
Servicio de generación de imágenes de platillos mediante la API de
inferencia de Hugging Face (Stable Diffusion XL).
"""
import requests

from src.config import HUGGINGFACE_API_TOKEN, HUGGINGFACE_IMAGE_API_URL
from src.utils.text_utils import extraer_nombre_platillo


def obtener_imagen_con_huggingface(receta: str):
    """Genera una imagen fotorrealista del platillo a partir del texto de la receta."""
    headers = {"Authorization": f"Bearer {HUGGINGFACE_API_TOKEN}"}
    nombre_platillo = extraer_nombre_platillo(receta)
    prompt_imagen = f"Photorealistic food photography of {nombre_platillo}, appetizing, studio lighting"
    try:
        response = requests.post(HUGGINGFACE_IMAGE_API_URL, headers=headers, json={"inputs": prompt_imagen})
        response.raise_for_status()
        return response.content, None
    except requests.exceptions.RequestException as e:
        error_msg = f"Error al generar la imagen: {str(e)}"
        print(f"Error en obtener_imagen_con_huggingface: {e}")
        return None, error_msg

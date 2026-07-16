"""
Configuración central de la aplicación GastronomIA.
Carga variables de entorno y configura los clientes de las APIs externas.
"""
import os
from google import genai
import streamlit as st
from dotenv import load_dotenv

# Encontrar la ruta absoluta de la carpeta raíz del proyecto
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ruta_env = os.path.join(BASE_DIR, ".env")

# Cargar el archivo .env forzando su ruta absoluta
load_dotenv(dotenv_path=ruta_env)

HUGGINGFACE_API_TOKEN = os.getenv("HUGGINGFACE_API_TOKEN")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Impresiones de depuración
print(f"--> Buscando archivo .env en: {ruta_env}")
print(f"--> ¿El archivo existe?: {os.path.exists(ruta_env)}")
print(f"--> ¿Clave encontrada?: {'Sí' if GOOGLE_API_KEY else 'No'}")

# Modelo de Gemini utilizado en toda la aplicación
GEMINI_MODEL_NAME = "gemini-2.5-flash"

# Endpoint de Hugging Face para generación de imágenes
HUGGINGFACE_IMAGE_API_URL = (
    "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-xl-base-1.0"
)

# Rutas de los archivos de persistencia (JSON)
DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
FAVORITOS_PATH = os.path.join(DATA_DIR, "favoritos.json")
PERFIL_SALUD_PATH = os.path.join(DATA_DIR, "perfil_salud.json")
RECETAS_COMPARTIDAS_PATH = os.path.join(DATA_DIR, "recetas_compartidas.json")
HISTORIAL_CHATS_PATH = os.path.join(DATA_DIR, "historial_chats.json")

# URL base utilizada para generar enlaces compartibles
BASE_URL = os.getenv("APP_BASE_URL", "http://localhost:8501")


def configurar_google_genai() -> genai.Client:
    """Inicializa y retorna el cliente oficial de Google GenAI."""
    if not GOOGLE_API_KEY:
        st.error("No se encontró la variable GOOGLE_API_KEY en el archivo .env.")
        return None
        
    try:
        # Inicializar el cliente pasándole explícitamente la API key
        return genai.Client(api_key=GOOGLE_API_KEY)
    except Exception as e:
        st.error(f"Error configurando la API de Google Gemini: {e}")
        return None

client = configurar_google_genai()
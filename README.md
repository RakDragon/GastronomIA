# GastronomIA 🍽️

Generador de recetas personalizadas con IA (Google Gemini), imágenes de platillos (Hugging Face)
y exportación a PDF, construido con Streamlit.

## Estructura del proyecto

```
gastronomia/
├── app.py                        # Punto de entrada de la app Streamlit
├── requirements.txt              # Dependencias
├── .env.example                  # Plantilla de variables de entorno
├── data/                         # Persistencia local en JSON (ignorada por git)
├── .vscode/                      # Configuración recomendada para VS Code
└── src/
    ├── config.py                 # Configuración y variables de entorno
    ├── state.py                  # Inicialización de st.session_state
    ├── data/
    │   ├── storage.py            # Carga/guardado de JSON (favoritos, perfil, etc.)
    │   └── chat_manager.py       # Gestión del historial de chats/recetas
    ├── services/
    │   ├── prompt_service.py     # Construcción de prompts para la IA
    │   ├── ai_service.py         # Integración con Google Gemini
    │   ├── image_service.py      # Generación de imágenes (Hugging Face)
    │   └── pdf_service.py        # Generación de PDF (ReportLab)
    ├── utils/
    │   ├── text_utils.py         # Limpieza de texto, markdown, nombres, IDs
    │   ├── validators.py         # Validaciones de formularios
    │   └── sharing.py            # Enlaces compartibles
    └── ui/
        ├── sidebar.py            # Barra lateral e historial de chats
        ├── modals.py             # Modal de error y modal de compartir
        ├── perfil_salud_page.py  # Página: Perfil de Salud
        ├── generar_receta_page.py# Página: Generar Receta
        ├── favoritos_page.py     # Página: Platillos Favoritos
        └── shared_recipe_view.py # Vista pública de receta compartida
```

## Requisitos previos

- Python 3.10 o superior
- Una clave de API de [Google Gemini](https://aistudio.google.com/app/apikey)
- Un token de acceso de [Hugging Face](https://huggingface.co/settings/tokens) (opcional, solo para
  generación de imágenes)

## Instalación

1. Clona o descomprime el proyecto y ábrelo en Visual Studio Code.

2. Crea y activa un entorno virtual:

   ```bash
   python -m venv .venv
   source .venv/bin/activate       # En Windows: .venv\Scripts\activate
   ```

3. Instala las dependencias:

   ```bash
   pip install -r requirements.txt
   ```

4. Configura tus variables de entorno:

   ```bash
   cp .env.example .env
   ```

   Luego edita `.env` y agrega tus claves:

   ```
   GOOGLE_API_KEY=tu_clave_de_google
   HUGGINGFACE_API_TOKEN=tu_token_de_huggingface
   ```

## Ejecución

```bash
streamlit run app.py
```

La aplicación estará disponible en `http://localhost:8501`.

## Persistencia de datos

Los datos del usuario (favoritos, perfil de salud, recetas compartidas e historial de chats) se
guardan como archivos JSON dentro de la carpeta `data/`. Esta carpeta está excluida de git para
evitar subir datos personales al repositorio.

## Notas de arquitectura

- **`src/services`** contiene toda la lógica de integración con APIs externas (Gemini, Hugging
  Face, generación de PDF), aislada de la interfaz.
- **`src/ui`** contiene únicamente lógica de presentación (Streamlit) y delega el trabajo de datos
  y de IA a `src/data` y `src/services`.
- **`src/utils`** agrupa funciones puras y reutilizables (sin dependencias de Streamlit, salvo
  `sharing.py`).
- El estado de sesión de Streamlit se inicializa en un único lugar (`src/state.py`) para evitar
  duplicación y facilitar el mantenimiento.

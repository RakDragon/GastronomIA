GastronomIA 🍽️ — Generador de Recetas Personalizadas con IA

GastronomIA es una aplicación web interactiva desarrollada en Python utilizando Streamlit, diseñada para transformar la experiencia culinaria mediante el uso de inteligencia artificial de última generación. La plataforma genera recetas altamente personalizadas basándose en los ingredientes disponibles del usuario, sus objetivos nutricionales y restricciones médicas o alérgicas.

El núcleo inteligente del proyecto utiliza el SDK oficial moderno para conectar con la API de Google Gemini (gemini-2.5-flash), garantizando un procesamiento rápido, validaciones de salud estructuradas mediante Pydantic y respuestas de alta fidelidad.

🚀 Características Principales

Generación Inteligente de Recetas: Creación de menús personalizados utilizando modelos avanzados de Gemini adaptados a tus ingredientes actuales.

Perfil de Salud y Moderación: Sistema automatizado que valida alergias e ingredientes restringidos configurados en el perfil de usuario.

Generación de Imágenes del Platillo: Integración con la API de inferencia de Hugging Face para ilustrar las recetas generadas de forma dinámica.

Exportación a PDF: Módulo integrado para descargar recetas en formato PDF profesional utilizando ReportLab.

Historial y Compartición: Gestión completa de chats previos, almacenamiento de favoritos locales y generación de enlaces compartibles.

🛠️ Requisitos Previos

Python 3.10 o superior

Una clave de API de Google Gemini

Un token de acceso de Hugging Face (opcional, solo para generación de imágenes)

📂 Estructura del Proyecto

gastronomia/
├── app.py                         # Punto de entrada de la app Streamlit
├── requirements.txt               # Dependencias del proyecto
├── .env.example                   # Plantilla de variables de entorno
├── data/                          # Persistencia local en JSON (ignorada por git)
├── .vscode/                       # Configuración recomendada para VS Code
└── src/
    ├── config.py                  # Configuración central y variables de entorno
    ├── state.py                   # Inicialización centralizada de st.session_state
    ├── data/
    │   ├── storage.py             # Carga/guardado de JSON (favoritos, perfil, etc.)
    │   └── chat_manager.py        # Gestión del historial de chats y recetas
    ├── services/
    │   ├── prompt_service.py      # Construcción dinámica de prompts para la IA
    │   ├── ai_service.py          # Integración directa con Google Gemini (google-genai)
    │   ├── image_service.py       # Generación de imágenes (Hugging Face)
    │   └── pdf_service.py         # Generación y formateo de PDF (ReportLab)
    ├── utils/
    │   ├── text_utils.py          # Limpieza de texto, markdown, nombres e IDs
    │   ├── validators.py          # Validaciones lógicas de formularios de la UI
    │   └── sharing.py             # Lógica para generación de enlaces compartibles
    └── ui/
        ├── sidebar.py             # Barra lateral y navegación del historial
        ├── modals.py              # Modal de error y modal de compartir recetas
        ├── perfil_salud_page.py   # Página: Configuración del Perfil de Salud
        ├── generar_receta_page.py # Página: Panel de Generación de Recetas
        ├── favoritos_page.py      # Página: Galería de Platillos Favoritos
        └── shared_recipe_view.py  # Vista pública de recetas compartidas


💻 Instalación y Configuración Local

Sigue estos pasos para desplegar la aplicación en tu entorno de desarrollo local:

1. Clonar el repositorio

git clone [https://github.com/RakDragon/GastronomIA.git](https://github.com/RakDragon/GastronomIA.git)
cd GastronomIA


2. Crear y activar un entorno virtual

python -m venv .venv
# En Windows (PowerShell):
.venv\Scripts\activate
# En Linux/macOS:
source .venv/bin/activate


3. Instalar dependencias

pip install -r requirements.txt


4. Configurar Variables de Env

Crea tu archivo de configuración a partir de la plantilla:

cp .env.example .env


Edita el archivo .env resultante y añade tus credenciales privadas (este archivo está protegido por .gitignore y nunca se subirá al repositorio público):

GOOGLE_API_KEY=tu_clave_de_google_aqui
HUGGINGFACE_API_TOKEN=tu_token_de_huggingface_aqui


🏃‍♂️ Ejecución

Inicia el servidor local de Streamlit desde la consola de comandos:

streamlit run app.py


La aplicación se desplegará de forma automática en tu navegador predeterminado bajo la dirección: http://localhost:8501.

🧠 Notas de Arquitectura y Persistencia

Desacoplamiento UI/Servicios: La capa src/ui contiene únicamente lógica de presentación de Streamlit, delegando todo el procesamiento pesado de negocio, tratamiento de datos y llamadas externas a los módulos de src/data y src/services.

Persistencia Segura: Los datos generados por el usuario (favoritos, perfiles médicos e historial de chats) se almacenan localmente en estructuras JSON dentro del directorio data/. Dicha carpeta cuenta con exclusión en Git para salvaguardar la privacidad de la información de prueba.

Gestión de Estado: La inicialización de variables reactivas se centraliza en src/state.py para evitar colisiones e inconsistencias de estado durante los ciclos de renderizado de Streamlit.

📝 Licencia

Este proyecto se encuentra bajo la licencia Abierta MIT.

----------------------------------------------------------------------------------------------------------------

GastronomIA 🍽️ — Personalized Recipe Generator with AI

GastronomIA is an interactive web application developed in Python using Streamlit, designed to transform the culinary experience through state-of-the-art artificial intelligence. The platform generates highly personalized recipes based on the user's available ingredients, nutritional goals, and medical or allergic restrictions.

The intelligent core of the project utilizes the official modern SDK to connect to the Google Gemini API (gemini-2.5-flash), ensuring fast processing, structured health validations using Pydantic, and high-fidelity responses.

🚀 Key Features

Intelligent Recipe Generation: Creation of personalized menus using advanced Gemini models tailored to your current ingredients.

Health Profile and Moderation: Automated system that validates allergies and restricted ingredients configured in the user profile.

Dish Image Generation: Integration with the Hugging Face inference API to dynamically illustrate generated recipes.

PDF Export: Integrated module to download recipes in professional PDF format using ReportLab.

History and Sharing: Full management of previous chats, local favorites storage, and shareable link generation.

🛠️ Prerequisites

Python 3.10 or higher

A Google Gemini API key

A Hugging Face access token (optional, only for image generation)

📂 Project Structure

gastronomia/
├── app.py                         # Entry point for the Streamlit app
├── requirements.txt               # Project dependencies
├── .env.example                   # Template for environment variables
├── data/                          # Local JSON persistence (ignored by git)
├── .vscode/                       # Recommended configuration for VS Code
└── src/
    ├── config.py                  # Central configuration and environment variables
    ├── state.py                   # Centralized initialization of st.session_state
    ├── data/
    │   ├── storage.py             # Loading/saving JSON (favorites, profile, etc.)
    │   └── chat_manager.py        # Chat history and recipe management
    ├── services/
    │   ├── prompt_service.py      # Dynamic prompt construction for AI
    │   ├── ai_service.py          # Direct integration with Google Gemini (google-genai)
    │   ├── image_service.py       # Image generation (Hugging Face)
    │   └── pdf_service.py         # PDF generation and formatting (ReportLab)
    ├── utils/
    │   ├── text_utils.py          # Text cleaning, markdown, names, and IDs
    │   ├── validators.py          # UI form validation logic
    │   └── sharing.py             # Logic for generating shareable links
    └── ui/
        ├── sidebar.py             # Sidebar and history navigation
        ├── modals.py              # Error modal and recipe sharing modal
        ├── perfil_salud_page.py   # Page: Health Profile Configuration
        ├── generar_receta_page.py # Page: Recipe Generation Panel
        ├── favoritos_page.py      # Page: Favorite Dishes Gallery
        └── shared_recipe_view.py  # Public view of shared recipes


💻 Local Installation and Setup

Follow these steps to deploy the application in your local development environment:

1. Clone the repository

git clone [https://github.com/RakDragon/GastronomIA.git](https://github.com/RakDragon/GastronomIA.git)
cd GastronomIA


2. Create and activate a virtual environment

python -m venv .venv
# On Windows (PowerShell):
.venv\Scripts\activate
# On Linux/macOS:
source .venv/bin/activate


3. Install dependencies

pip install -r requirements.txt


4. Configure Environment Variables

Create your configuration file from the template:

cp .env.example .env


Edit the resulting .env file and add your private credentials (this file is protected by .gitignore and will never be uploaded to the public repository):

GOOGLE_API_KEY=your_google_key_here
HUGGINGFACE_API_TOKEN=your_huggingface_token_here


🏃‍♂️ Running the Application

Start the local Streamlit server from the command line:

streamlit run app.py


The application will automatically deploy in your default web browser at: http://localhost:8501.

🧠 Architecture and Persistence Notes

UI/Services Decoupling: The src/ui layer contains only Streamlit presentation logic, delegating all heavy business processing, data handling, and external calls to the src/data and src/services modules.

Secure Persistence: User-generated data (favorites, medical profiles, and chat history) are stored locally in JSON structures within the data/ directory. This folder is excluded in Git to safeguard the privacy of test information.

State Management: The initialization of reactive variables is centralized in src/state.py to prevent state collisions and inconsistencies during Streamlit rendering cycles.

📝 License

This project is licensed under the MIT License.
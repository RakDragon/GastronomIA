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

## 📂 Project Structure

```text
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
        └── shared_recipe_view.py  # Public view of shared recipes```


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
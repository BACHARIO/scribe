import os
from dotenv import load_dotenv

# Charge les variables depuis le fichier .env
load_dotenv()

# Clé API Groq
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Noms des modèles centralisés ici (à choisir toi-même après lecture de la doc Groq)
STT_MODEL = os.getenv("GROQ_STT_MODEL")
LLM_MODEL = os.getenv("GROQ_LLM_MODEL")

# Échec explicite si la clé est absente
if not GROQ_API_KEY:
    raise ValueError(
        "GROQ_API_KEY is missing. Please create a .env file based on .env.example "
        "and set your Groq API key before running Scribe."
    )
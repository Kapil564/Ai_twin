import os
from dotenv import load_dotenv

load_dotenv()

OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.1")
FISH_API_KEY = os.getenv("FISH_API_KEY")
FISH_MODEL_ID = os.getenv("FISH_MODEL_ID")
PORTRAIT_PATH = os.getenv("PORTRAIT_PATH")
DRIVER_VIDEO = os.getenv("DRIVER_VIDEO")
OUTPUT_DIR = "outputs"

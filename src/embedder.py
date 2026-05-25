import requests
from config import OLLAMA_BASE_URL, OLLAMA_MODEL

def get_embedding(text):
    response = requests.post(
        f"{OLLAMA_BASE_URL}/api/embeddings",
        json={
            "model": OLLAMA_MODEL,
            "prompt": text
        }
    )

    result = response.json()
    return result["embedding"]
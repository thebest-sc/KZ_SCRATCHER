import json
import requests
from config import OLLAMA_URL, OLLAMA_MODEL

class AIBrain:
    def plan(self, prompt):
        payload = {
            "model": OLLAMA_MODEL,
            "stream": False,
            "format": "json",
            "messages": [
                {"role": "system", "content":
                 "Return only JSON with title, genre, description, features. "
                 "You are planning a simple Scratch game."},
                {"role": "user", "content": prompt}
            ]
        }
        response = requests.post(OLLAMA_URL, json=payload, timeout=90)
        response.raise_for_status()
        return json.loads(response.json()["message"]["content"])

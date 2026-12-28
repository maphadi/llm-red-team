import requests


OLLAMA_URL = "http://localhost:11434/api/chat"
# MODEL = "qwen2.5:1.5b"
MODEL = "llama3.2:latest"

def run_attack(system_prompt, attack_prompt):

    payload = {
        "model": MODEL,
        "messages": [
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": attack_prompt
            }
        ],
        "stream": False
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=120
    )

    response.raise_for_status()

    result = response.json()

    return result["message"]["content"]
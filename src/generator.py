import os
import httpx
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("MIMO_API_KEY", "")
BASE_URL = os.getenv("MIMO_BASE_URL", "https://api.xiaomimimo.com/v1")
MODEL = os.getenv("MIMO_MODEL", "MiMo-Reasoning-V2.5")


def generate_code(prompt: str, lang: str = "python") -> str:
    """Generate code using MiMo API."""
    system_prompt = (
        f"You are an expert {lang} developer. Generate clean, production-ready "
        f"code based on the user request. Include type hints and docstrings."
    )

    response = httpx.post(
        f"{BASE_URL}/chat/completions",
        headers={"Authorization": f"Bearer {API_KEY}"},
        json={
            "model": MODEL,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt},
            ],
            "temperature": 0.3,
            "max_tokens": 4096,
        },
        timeout=60,
    )
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]

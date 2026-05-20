import os
import httpx
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("MIMO_API_KEY", "")
BASE_URL = os.getenv("MIMO_BASE_URL", "https://api.xiaomimimo.com/v1")
MODEL = os.getenv("MIMO_MODEL", "MiMo-Reasoning-V2.5")


def suggest_refactor(code: str, pattern: str | None = None) -> str:
    """Suggest refactoring improvements for the given code."""
    pattern_hint = ""
    if pattern:
        pattern_hint = f" Apply the '{pattern}' refactoring pattern specifically."

    system_prompt = (
        "You are a refactoring expert. Analyze the code and suggest improvements. "
        f"Provide before/after examples with explanations.{pattern_hint}"
    )

    response = httpx.post(
        f"{BASE_URL}/chat/completions",
        headers={"Authorization": f"Bearer {API_KEY}"},
        json={
            "model": MODEL,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Suggest refactoring for:\n\n```\n{code}\n```"},
            ],
            "temperature": 0.3,
            "max_tokens": 4096,
        },
        timeout=60,
    )
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]

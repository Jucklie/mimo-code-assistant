import os
import httpx
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("MIMO_API_KEY", "")
BASE_URL = os.getenv("MIMO_BASE_URL", "https://api.xiaomimimo.com/v1")
MODEL = os.getenv("MIMO_MODEL", "MiMo-Reasoning-V2.5")


def review_code(code: str, focus: str = "all") -> str:
    """Review code for bugs, security issues, and improvements."""
    focus_map = {
        "security": "Focus on security vulnerabilities, injection risks, and auth issues.",
        "performance": "Focus on performance bottlenecks, memory leaks, and optimization.",
        "style": "Focus on code style, readability, and best practices.",
        "all": "Review for security, performance, style, and correctness.",
    }

    system_prompt = (
        "You are a senior code reviewer. Analyze the code and provide actionable feedback. "
        f"{focus_map.get(focus, focus_map['all'])} "
        "Format: list issues with severity (HIGH/MED/LOW) and suggested fix."
    )

    response = httpx.post(
        f"{BASE_URL}/chat/completions",
        headers={"Authorization": f"Bearer {API_KEY}"},
        json={
            "model": MODEL,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Review this code:\n\n```\n{code}\n```"},
            ],
            "temperature": 0.2,
            "max_tokens": 4096,
        },
        timeout=60,
    )
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]

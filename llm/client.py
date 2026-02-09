# llm/client.py

import requests
from requests.exceptions import ReadTimeout, RequestException

BASE_URL = "" 
API_KEY = ""  # use your own

HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
    "Connection": "close"
}


def call_llm(prompt: str, model: str = "gpt-oss:20b") -> str: #change llm
    url = f"{BASE_URL}/api/generate"

    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False
    }

    try:
        resp = requests.post(
            url,
            headers=HEADERS,
            json=payload,
            timeout=180 
        )
        resp.raise_for_status()

    except ReadTimeout:
        return "⚠️ LLM 回應逾時，請稍後再試（模型忙碌）"

    except RequestException as e:
        return f"❌ LLM 連線失敗：{e}"

    return resp.json().get("response", "").strip()

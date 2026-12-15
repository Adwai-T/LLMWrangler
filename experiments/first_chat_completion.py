import json

import httpx

BASE_URL = "http://127.0.0.1:1234/v1"
MODEL = "qwen/qwen3-1.7b"

payload = {
    "model": MODEL,
    "messages": [
        {
            "role": "system",
            "content": "You are a helpful programming assistant.",
        },
        {
            "role": "user",
            "content": "Explain Python dictionaries in three sentences.",
        },
    ],
    "temperature": 0.3,
    "max_tokens": 512,
    "stream": False,
}

response = httpx.post(
    f"{BASE_URL}/chat/completions",
    json=payload,
    timeout=120.0,
)

response.raise_for_status()

data = response.json()

print(json.dumps(data, indent=4, ensure_ascii=False))
import httpx

BASE_URL = "http://127.0.0.1:1234/v1"

response = httpx.get(
    f"{BASE_URL}/models",
    timeout=10.0,
)

response.raise_for_status()

data = response.json()

print(data)
import httpx
from app.domain.protocols import MLClientProtocol

class FastAPIClient(MLClientProtocol):
    def __init__(self, base_url: str = "http://127.0.0.1:8000"):
        self.base_url = base_url

    def predict(self, data: dict) -> dict:
        response = httpx.post(f"{self.base_url}/predict", json=data, timeout=10.0)
        response.raise_for_status()
        return response.json()
from typing import Protocol
from app.domain.entities import LoanRequest, PredictionResult

# Интерфейс модели
class MLModelProtocol(Protocol):
    def predict(self, request: LoanRequest) -> PredictionResult:
        ...
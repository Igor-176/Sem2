from app.domain.entities import LoanRequest, PredictionResult
from app.domain.protocols import MLModelProtocol

# Сервис предсказаний
class PredictionService:
    def __init__(self, model: MLModelProtocol):
        self.model = model

    def predict_loan(self, request: LoanRequest) -> PredictionResult:
        return self.model.predict(request)
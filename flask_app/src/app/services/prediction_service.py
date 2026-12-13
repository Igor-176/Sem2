import json
from app.domain.entities import PredictionRecord
from app.domain.protocols import PredictionRepositoryProtocol, MLClientProtocol

class PredictionService:
    def __init__(self, ml_client: MLClientProtocol, repo: PredictionRepositoryProtocol):
        self.ml_client = ml_client
        self.repo = repo

    def make_prediction(self, user_id: int, data: dict) -> dict:
        result = self.ml_client.predict(data)
        status = "Одобрено" if result["approved"] else "Отказано"
        self.repo.create(PredictionRecord(
            id=None, user_id=user_id, input_data=json.dumps(data), prediction=status, created_at=None
        ))
        return result
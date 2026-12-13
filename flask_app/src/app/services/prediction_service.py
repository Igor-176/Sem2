import json
from app.domain.entities import PredictionRecord
from app.domain.protocols import PredictionRepositoryProtocol, MLClientProtocol

class PredictionService:
    def __init__(self, ml_client: MLClientProtocol, repo: PredictionRepositoryProtocol):
        self.ml_client = ml_client
        self.repo = repo

    def make_prediction(self, user_id: int, data: dict) -> dict:
        # 1. Получаем ответ от ML API
        result = self.ml_client.predict(data)
        status = "Одобрено" if result["approved"] else "Отказано"
        
        # 2. Сохранить в БД
        try:
            record = PredictionRecord(
                id=None, 
                user_id=user_id, 
                input_data=json.dumps(data, ensure_ascii=False), # ensure_ascii для русского языка
                prediction=status, 
                created_at=None
            )
            self.repo.create(record)
            print(f"DEBUG: Успешно сохранено в БД для пользователя {user_id}")
        except Exception as e:
            print(f"DEBUG: ОШИБКА СОХРАНЕНИЯ В БД: {e}")
            # Не прерываем работу, просто возвращаем результат, чтобы пользователь увидел ответ
            pass
        
        return result
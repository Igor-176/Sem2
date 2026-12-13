import joblib
import numpy as np
from app.domain.entities import LoanRequest, PredictionResult
from app.domain.protocols import MLModelProtocol

# Реализация модели
class SklearnModel(MLModelProtocol):
    def __init__(self, model_path: str = "model.joblib"):
        self.model = joblib.load(model_path)
        self.feature_names = [
            "age", "income", "loan_amount", "loan_term", 
            "credit_history", "dependents", "monthly_payment"
        ]

    def predict(self, request: LoanRequest) -> PredictionResult:
        features = np.array([[
            request.age, request.income, request.loan_amount,
            request.loan_term, request.credit_history,
            request.dependents, request.monthly_payment
        ]])
        
        prediction = int(self.model.predict(features)[0])
        probabilities = self.model.predict_proba(features)[0]
        approval_probability = float(probabilities[1])
        approved = bool(prediction == 1)
        
        if approved:
            message = f"Кредит одобрен. Вероятность возврата: {approval_probability * 100:.1f}%"
        else:
            message = f"В кредите отказано. Вероятность возврата: {approval_probability * 100:.1f}%"

        return PredictionResult(approved, approval_probability, message)
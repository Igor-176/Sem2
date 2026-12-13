from app.domain.entities import LoanRequest, PredictionResult
from app.domain.protocols import MLModelProtocol

class SklearnModel(MLModelProtocol):
    def __init__(self, model_path: str = "model.joblib"):
        # Модель нам больше не нужна, но мы оставляем заглушку для совместимости
        pass

    def predict(self, request: LoanRequest) -> PredictionResult:
        # 1. Считаем ежемесячный платеж по новому кредиту (аннуитет, 20% годовых)
        monthly_income = request.income / 12
        monthly_rate = 0.20 / 12
        n = request.loan_term
        S = request.loan_amount
        
        if n > 0:
            new_payment = S * (monthly_rate * (1 + monthly_rate)**n) / ((1 + monthly_rate)**n - 1)
        else:
            new_payment = S

        total_payment = new_payment + request.monthly_payment
        dti = total_payment / monthly_income

        # 2. Базовый скор (начинаем с 100%)
        score = 1.0

        # 3. Штрафы (как в реальном банке)
        # Плохая кредитная история - обнуляем
        if request.credit_history == 0:
            score = 0.0
        else:
            # Штраф за возраст
            if request.age < 21:
                score -= 0.3
            elif request.age > 60:
                score -= 0.1
            
            # Штраф за долговую нагрузку (DTI)
            if dti > 0.5:
                score -= 0.5  # Очень высокий риск
            elif dti > 0.3:
                score -= 0.2  # Средний риск
            
            # Штраф за иждивенцев
            score -= request.dependents * 0.05
            
            # Штраф за сумму кредита (если больше 5 годовых доходов)
            if request.loan_amount > (request.income * 12 * 5):
                score -= 0.3

        # 4. Ограничиваем от 0 до 1
        score = max(0.0, min(1.0, score))
        
        approved = score >= 0.5  # Если больше 50% — одобряем
        
        if approved:
            message = f"Кредит одобрен. Вероятность возврата: {score * 100:.1f}%"
        else:
            message = f"В кредите отказано. Вероятность возврата: {score * 100:.1f}%"

        return PredictionResult(approved, score, message)
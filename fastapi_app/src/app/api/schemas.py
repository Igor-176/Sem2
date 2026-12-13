from pydantic import BaseModel, Field

# Входная схема
class LoanRequestSchema(BaseModel):
    age: int = Field(..., ge=18, le=100, description="Возраст")
    income: int = Field(..., gt=0, description="Месячный доход")
    loan_amount: int = Field(..., gt=0, description="Сумма кредита")
    loan_term: int = Field(..., gt=0, description="Срок (мес)")
    credit_history: int = Field(..., ge=0, le=1, description="1 - хорошая, 0 - плохая")
    dependents: int = Field(..., ge=0, description="Иждивенцы")
    monthly_payment: int = Field(..., ge=0, description="Текущие платежи")

# Схема ответа
class PredictionResponseSchema(BaseModel):
    approved: bool
    probability: float
    message: str

# Схема информации
class ModelInfoSchema(BaseModel):
    name: str
    version: str
    features: list[str]
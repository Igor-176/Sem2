from dataclasses import dataclass

# Входные данные
@dataclass
class LoanRequest:
    age: int
    income: int
    loan_amount: int
    loan_term: int
    credit_history: int
    dependents: int
    monthly_payment: int

# Результат
@dataclass
class PredictionResult:
    approved: bool
    probability: float
    message: str
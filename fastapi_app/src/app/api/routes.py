from fastapi import APIRouter
from app.api.schemas import LoanRequestSchema, PredictionResponseSchema, ModelInfoSchema
from app.services.prediction_service import PredictionService
from app.infrastructure.model import SklearnModel
from app.domain.entities import LoanRequest

router = APIRouter()

# Инициализация
model = SklearnModel(model_path="model.joblib")
service = PredictionService(model=model)

# Проверка статуса
@router.get("/health")
def health_check():
    return {"status": "ok"}

# Информация о модели
@router.get("/model-info", response_model=ModelInfoSchema)
def model_info():
    return ModelInfoSchema(
        name="RandomForest Credit Scoring",
        version="1.0.0",
        features=model.feature_names
    )

# Предсказание
@router.post("/predict", response_model=PredictionResponseSchema)
def predict_loan(request: LoanRequestSchema):
    domain_request = LoanRequest(
        age=request.age, income=request.income, loan_amount=request.loan_amount,
        loan_term=request.loan_term, credit_history=request.credit_history,
        dependents=request.dependents, monthly_payment=request.monthly_payment
    )
    result = service.predict_loan(domain_request)
    return PredictionResponseSchema(
        approved=result.approved, probability=result.probability, message=result.message
    )
from fastapi import FastAPI
from app.api.routes import router

# Приложение
app = FastAPI(
    title="ML Credit Scoring API",
    description="API для оценки кредитного риска",
    version="1.0.0"
)

app.include_router(router)

# Корневой эндпоинт
@app.get("/")
def root():
    return {"message": "ML API is running. Go to /docs"}
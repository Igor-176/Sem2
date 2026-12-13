from dataclasses import dataclass
from datetime import datetime

# Пользователь
@dataclass
class User:
    id: int | None
    username: str
    hashed_password: str
    created_at: datetime

# Запись истории
@dataclass
class PredictionRecord:
    id: int | None
    user_id: int
    input_data: str  # JSON строка
    prediction: str  # Одобрено/Отказано
    created_at: datetime
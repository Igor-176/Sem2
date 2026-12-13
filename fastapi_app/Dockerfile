FROM python:3.11-slim

WORKDIR /app

# Копируем файлы проекта
COPY pyproject.toml uv.lock ./
COPY src/ ./src/
COPY model.joblib ./

# Устанавливаем uv и зависимости
RUN pip install uv && uv sync --frozen --no-dev

# Устанавливаем переменную окружения для поиска модулей
ENV PYTHONPATH=/app/src

# Запускаем сервер
CMD ["uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
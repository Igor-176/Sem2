FROM python:3.11-slim

WORKDIR /app

# Копируем файлы проекта
COPY pyproject.toml uv.lock ./
COPY src/ ./src/

# Устанавливаем uv и зависимости
RUN pip install uv && uv sync --frozen --no-dev
RUN pip install psycopg2-binary

# Устанавливаем переменную окружения для поиска модулей
ENV PYTHONPATH=/app/src
ENV FLASK_DEBUG=1

# Запускаем Flask
CMD ["uv", "run", "flask", "run", "--host", "0.0.0.0", "--port", "5000"]
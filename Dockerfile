FROM python:3.11-slim

WORKDIR /app

# Устанавливаем зависимости
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копируем весь проект
COPY . .

# создаём папку для логов
RUN mkdir -p /app/logs

# запуск приложения
CMD ["python", "app.py"]
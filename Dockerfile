FROM python:3.11-slim

ENV BOT_TOKEN=$BOT_TOKEN

WORKDIR /app2

# Установка системных зависимостей
RUN apt-get update && apt-get install -y \
    libjpeg-dev \
    zlib1g-dev \
    && rm -rf /var/lib/apt/lists/*

# Копирование requirements.txt и установка Python зависимостей
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копирование исходного кода
COPY . .

# Создание пользователя для безопасности
RUN useradd -m -u 1000 botuser
USER botuser

# Запуск бота
CMD ["python", "app2.py"]
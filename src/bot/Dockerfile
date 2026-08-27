FROM python:3.12-slim
WORKDIR /app
COPY src/bot/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY src/bot/bot.py .
CMD ["python", "bot.py"]

FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY backend ./backend
WORKDIR /app/backend
CMD ["uvicorn", "api:app", "--host", "0.0.0.0"]
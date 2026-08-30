FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

RUN useradd \
    --create-home \
    --uid 10001 \
    trainingapp

COPY requirements.txt .

RUN pip install \
    --no-cache-dir \
    -r requirements.txt

COPY app.py .
COPY templates ./templates

USER trainingapp

EXPOSE 8000

CMD [
    "gunicorn",
    "--bind",
    "0.0.0.0:8000",
    "--workers",
    "2",
    "--threads",
    "2",
    "--timeout",
    "30",
    "app:app"
]

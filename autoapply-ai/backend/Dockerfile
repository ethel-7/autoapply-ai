FROM python:3.11-slim

WORKDIR /app

# system deps for Postgres and Playwright (playwright not needed in backend but harmless)
RUN apt-get update && apt-get install -y --no-install-recommends     build-essential     libpq-dev     curl   && rm -rf /var/lib/apt/lists/*

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# copy app and shared module
COPY app/ ./app/
COPY ../shared ./shared

ENV PYTHONPATH=/app

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

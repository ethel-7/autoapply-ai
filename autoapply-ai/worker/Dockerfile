FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends     build-essential     libpq-dev     curl   && rm -rf /var/lib/apt/lists/*

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Install Playwright browsers (chromium only)
RUN playwright install chromium

# copy worker script and shared tasks
COPY worker.py ./
COPY ../shared ./shared
COPY ../backend/app/models.py ./app/models.py

ENV PYTHONPATH=/app

CMD ["python", "worker.py"]

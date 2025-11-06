FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src
COPY data/raw/zip_code_market_tracker.tsv000 ./data/raw/

CMD ["python", "-m", "src.pipeline.main"]
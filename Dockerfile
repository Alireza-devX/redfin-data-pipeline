FROM python:3.9-slim

WORKDIR /app

COPY setup.py ./
COPY src/ ./src/ 

RUN pip install -e .

CMD ["python", "-m", "pipeline.main"]
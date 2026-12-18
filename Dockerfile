FROM python:3.12-slim

WORKDIR /app

COPY calculator.py .
COPY batch_calculator.py .
COPY batch_runner.py .

CMD ["python3", "batch_runner.py"]


FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

# Cloud services tell us the port in the PORT variable. On your laptop PORT is empty, so we use 8000.
# (Shell form on purpose: the shell replaces ${PORT:-8000} before uvicorn starts.)
CMD uvicorn app:app --host 0.0.0.0 --port ${PORT:-9000}

FROM python:3.13-slim

WORKDIR /app

# system deps
RUN apt-get update && apt-get install -y --no-install-recommends build-essential gcc git && rm -rf /var/lib/apt/lists/*

COPY backend/requirements.txt ./requirements.txt
COPY backend/requirements-dev.txt ./requirements-dev.txt

RUN python -m pip install --upgrade pip
RUN pip install -r requirements.txt || true
RUN if [ -f requirements-dev.txt ]; then pip install -r requirements-dev.txt || true; fi

COPY backend/ /app/

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

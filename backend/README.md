# ECG Classifier Backend

This backend receives an uploaded ECG image and returns a placeholder response.

## Run locally

1. Create a Python virtual environment:

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Start the server:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## API Endpoints

- `GET /health` — service health check
- `POST /analyze` — upload an ECG image file

`POST /analyze` expects form-data with field name `image`.

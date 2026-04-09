# Address Book API (FastAPI)

## Setup

```bash
pip install -r requirements.txt
```

## Run

```bash
# Option 1: Using Python module (recommended)
python -m uvicorn app.main:app --reload

# Option 2: Using the startup script
python run.py
```

## Swagger Docs
Open:
http://127.0.0.1:8000/docs

## Features
- Create address
- Update address
- Delete address
- Get all addresses
- Get nearby addresses using coordinates + distance

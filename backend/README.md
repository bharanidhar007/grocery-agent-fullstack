# Grocery Agent Backend

This is a simple FastAPI backend for the Grocery Agent MVP.

## Run
1. Create virtualenv and activate it (python3.10+ recommended)
2. pip install -r requirements.txt
3. uvicorn app.main:app --reload --port 8000

Endpoint: POST /process_basket
Body example:
{
  "zip_code": "02139",
  "items": [{"name":"bananas","qty":3},{"name":"milk","qty":1}]
}

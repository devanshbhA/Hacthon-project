# UniGo - Bus Booking (Frontend + Python Backend)

## Prerequisites
- Python 3.9+
- pip

## Setup (Backend)
```bash
# From project root
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python backend/app.py
```
Backend will serve at `http://127.0.0.1:5000`.

## Run (Frontend)
Open `index.html` in your browser (or serve statically using any http server).

## API Endpoints
- POST `/api/search` body: `{ from, to, date, passengers }`
- POST `/api/book` body: `{ busId, passengers, userId }`
- GET `/api/points?userId=demo-user`

## Notes
- Demo data is in-memory and resets on restart.
- CORS enabled for local development.

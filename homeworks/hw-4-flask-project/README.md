# HW4 - Flask server

Small Flask app for homework 4.

## Endpoints

- `GET /` — server info
- `GET /author` — author info (JSON)
- `GET /sum?a=1&b=2` — sum of two integers (JSON)

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python server.py

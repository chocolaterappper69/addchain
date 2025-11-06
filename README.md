# AidChain — GPT + Google Maps (MVP)
This project is an AidChain starter: incidents are auto-classified with OpenAI, geocoded with Google Maps, and shown on a map.

## Quick start (using Docker)
1. Copy `.env.example` to `.env` and fill values for `OPENAI_API_KEY` and `GMAPS_KEY` and `REACT_APP_GMAPS_KEY`.
2. Run:
   ```
   docker compose up -d --build
   ```
3. Backend docs: http://localhost:8000/docs
4. Frontend: http://localhost:3000

## Local (without Docker)
Backend:
```
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Frontend:
```
cd frontend
npm install
REACT_APP_GMAPS_KEY=your_key npm start
```

## What was added
- OpenAI integration to classify & summarize incidents
- Google Maps geocoding for text locations
- React map (using @react-google-maps/api) and a report form

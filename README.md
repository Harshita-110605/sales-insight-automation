# AI Sales Insight Automation

## Features
- Upload sales CSV
- Generate AI summary using Groq
- Email summary to user
- Dockerized FastAPI backend

## Run Locally
pip install -r backend/requirements.txt
uvicorn backend.main:app --reload

## Run with Docker
docker build -t sales-ai-app .
docker run -p 8000:8000 sales-ai-app

## API Docs
http://localhost:8000/docs
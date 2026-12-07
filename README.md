# ITSM-Lite — AI-Powered IT Support Ticket System

## What it does
Submit IT support tickets → AI automatically classifies category and priority using Gemini 1.5 Flash → Track resolution status across a real-time dashboard.

## Tech Stack
- Backend: Python + FastAPI + SQLAlchemy + SQLite
- AI: Google Gemini 1.5 Flash (function-style structured output)
- Frontend: Vanilla HTML/JS + Tailwind CSS
- Deploy: Railway

## Architecture
[paste your Day 1 paper diagram here — photograph it]

## AI Feature
POST /tickets/{id}/classify → calls Gemini with the ticket content → returns structured JSON (category + priority) → updates DB → ai_classified flag set to true

Separation principle: ai_service.py is fully isolated. If Gemini is unavailable, all CRUD operations continue normally.

## Setup
pip install -r requirements.txt
Add GEMINI_API_KEY to .env
uvicorn main:app --reload
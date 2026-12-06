from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, crud, schemas
from database import engine, get_db

from ai_service import classify_ticket as ai_classify

from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
import os

models.Base.metadata.create_all(bind = engine) # creates itsm.db on first run

app = FastAPI(title = "ITSM-Lite", version = "1.0")

@app.post("/tickets", response_model = schemas.TicketResponse, status_code = 201)
def create_ticket(ticket: schemas.TicketCreate, db: Session = Depends(get_db)):
    return crud.create_ticket(db, ticket)

@app.get("/tickets", response_model = list[schemas.TicketResponse])
def list_tickets(status: str = None, db: Session = Depends(get_db)):
    return crud.get_tickets(db, status)

@app.get("/tickets/{ticket_id}", response_model = schemas.TicketResponse)
def get_ticket(ticket_id: int, db: Session = Depends(get_db)):
    ticket = crud.get_ticket(db, ticket_id)
    if not ticket:
        raise HTTPException(status_code = 404, detail = "Ticket not found")
    return ticket

@app.patch("/tickets/{ticket_id}", response_model = schemas.TicketResponse)
def update_ticket(ticket_id: int, update: schemas.TicketUpdate, db: Session = Depends(get_db)):
    ticket = crud.update_ticket(db, ticket_id, update)
    if not ticket:
        raise HTTPException(status_code = 404, detail = "Ticket not found")
    return ticket

@app.delete("/tickets/{ticket_id}")
def delete_ticket(ticket_id: int, db: Session = Depends(get_db)):
    ticket = crud.delete_ticket(db, ticket_id)
    if not ticket:
        raise HTTPException(status_code = 404, detail = "Ticket not found")
    return {"message": f"Ticket {ticket_id} deleted"}

@app.post("/tickets/{ticket_id}/classify", response_model = schemas.TicketResponse)
def classify_ticket(ticket_id: int, db: Session = Depends(get_db)):
    ticket = crud.get_ticket(db, ticket_id)
    if not ticket:
        raise HTTPException(status_code = 404, detail = "Ticket not found")

    try:
        result = ai_classify(ticket.title, ticket.description)
        return crud.apply_ai_classification(
            db, ticket_id,
            category = result["category"],
            priority = result["priority"]
        )
    except ValueError as e:
        raise HTTPException(status_code=502, detail=f"AI classification failed: {str(e)}")
    except Exception:
        raise HTTPException(status_code = 503, detail = "AI service temporarily unavailable")

os.makedirs("static", exist_ok = True)
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class = HTMLResponse)
def serve_dashboard():
    with open("static/index.html", "r", encoding="utf-8") as f:
        return f.read()
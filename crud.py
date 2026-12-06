from sqlalchemy.orm import Session
from models import Ticket
from schemas import TicketCreate, TicketUpdate

def create_ticket(db: Session, ticket: TicketCreate) -> Ticket:
    db_ticket = Ticket(
        title = ticket.title,
        description = ticket.description
    )
    db.add(db_ticket)
    db.commit()
    db.refresh(db_ticket)
    return db_ticket

# Getting the list of tickets that are of the status you've mentioned
def get_tickets(db: Session, status: str = None):
    query = db.query(Ticket)
    if status:
        query = query.filter(Ticket.status == status)
    return query.all()

# Same getting but specific ticket with ID
def get_ticket(db: Session, ticket_id: int):
    return db.query(Ticket).filter(Ticket.id == ticket_id).first()

def update_ticket(db: Session, ticket_id: int, update: TicketUpdate):
    ticket = get_ticket(db, ticket_id)
    if not ticket:
        return None
    if update.status:
        ticket.status = update.status
    if update.priority:
        ticket.priority = update.priority
    db.commit()
    db.refresh(ticket)
    return ticket

def delete_ticket(db: Session, ticket_id: int):
    ticket = get_ticket(db, ticket_id)
    if not ticket:
        return None
    db.delete(ticket)
    db.commit()
    return ticket

def apply_ai_classification(db: Session, ticket_id: int, category: str, priority: str): 
    ticket = get_ticket(db, ticket_id)
    if not ticket:
        return None
    ticket.category = category
    ticket.priority = priority
    ticket.ai_classifier = True
    db.commit()
    db.refresh(ticket)
    return ticket
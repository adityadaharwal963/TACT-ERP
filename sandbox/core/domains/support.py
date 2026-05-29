from datetime import datetime, date
from django.forms.models import model_to_dict
from core.models import SupportTicket, Customer
from core.models import SupportTicketStatus

def _serialize(instance) -> dict:
    data = model_to_dict(instance)
    for field in instance._meta.fields:
        val = getattr(instance, field.name)
        if isinstance(val, (date, datetime)):
            data[field.name] = val.isoformat()
    return data

# ── Support ────────────────────────────────────────────────
# Models: SupportTicket, Customer

def create_support_ticket(customer_id: int, issue_description: str, status: str) -> dict:
    try:
        customer = Customer.objects.get(pk=customer_id)
    except Customer.DoesNotExist:
        raise ValueError(f"Customer with id {customer_id} not found")

    valid_statuses = [c[0] for c in SupportTicketStatus.choices]
    if status not in valid_statuses:
        raise ValueError(f"Invalid status '{status}'. Must be one of: {valid_statuses}")

    ticket = SupportTicket.objects.create(
        CustomerID=customer,
        IssueDescription=issue_description,
        Status=status
    )
    return _serialize(ticket)

def get_support_ticket(ticket_id: int) -> dict:
    try:
        ticket = SupportTicket.objects.get(pk=ticket_id)
        return _serialize(ticket)
    except SupportTicket.DoesNotExist:
        raise ValueError(f"SupportTicket with id {ticket_id} not found")

def list_support_tickets(customer_id: int = None, status: str = None) -> list:
    qs = SupportTicket.objects.all()
    if customer_id is not None:
        try:
            customer = Customer.objects.get(pk=customer_id)
            qs = qs.filter(CustomerID=customer)
        except Customer.DoesNotExist:
            raise ValueError(f"Customer with id {customer_id} not found")
            
    if status is not None:
        valid_statuses = [c[0] for c in SupportTicketStatus.choices]
        if status not in valid_statuses:
            raise ValueError(f"Invalid status '{status}'. Must be one of: {valid_statuses}")
        qs = qs.filter(Status=status)
        
    return [_serialize(t) for t in qs]

def update_support_ticket(ticket_id: int, **fields) -> dict:
    ALLOWED = {'CustomerID', 'IssueDescription', 'Status'}
    invalid = set(fields.keys()) - ALLOWED
    if invalid:
        raise ValueError(f"Invalid fields: {invalid}. Allowed: {ALLOWED}")

    if 'Status' in fields:
        valid_statuses = [c[0] for c in SupportTicketStatus.choices]
        if fields['Status'] not in valid_statuses:
            raise ValueError(f"Invalid status '{fields['Status']}'. Must be one of: {valid_statuses}")

    try:
        ticket = SupportTicket.objects.get(pk=ticket_id)
    except SupportTicket.DoesNotExist:
        raise ValueError(f"SupportTicket with id {ticket_id} not found")

    if 'CustomerID' in fields:
        try:
            customer = Customer.objects.get(pk=fields['CustomerID'])
            fields['CustomerID'] = customer
        except Customer.DoesNotExist:
            raise ValueError(f"Customer with id {fields['CustomerID']} not found")

    for k, v in fields.items():
        setattr(ticket, k, v)
    ticket.save()
    return _serialize(ticket)

def delete_support_ticket(ticket_id: int) -> dict:
    try:
        ticket = SupportTicket.objects.get(pk=ticket_id)
        ticket.delete()
        return {"deleted": True, "ticket_id": ticket_id}
    except SupportTicket.DoesNotExist:
        raise ValueError(f"SupportTicket with id {ticket_id} not found")

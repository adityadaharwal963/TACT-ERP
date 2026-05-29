import os
import django
import sys
from typing import Optional

# Setup Django environment
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'erp_project.settings')
django.setup()

from fastmcp import FastMCP
from core.domains import support

mcp = FastMCP("ERP-Support")

@mcp.tool()
def create_support_ticket(customer_id: int, issue_description: str) -> dict:
    """Create a new support ticket.
    """
    return support.create_support_ticket(customer_id=customer_id, issue_description=issue_description, status='OPEN')

@mcp.tool()
def get_support_ticket(ticket_id: int) -> dict:
    """Fetch a single support ticket."""
    return support.get_support_ticket(ticket_id)

@mcp.tool()
def list_support_tickets(customer_id: Optional[int] = None, status: Optional[str] = None) -> list:
    """Fetch multiple support tickets with optional filters.
    status options : ['OPEN', 'IN_PROGRESS', 'RESOLVED', 'CLOSED']
    """
    return support.list_support_tickets(customer_id=customer_id, status=status.upper())

@mcp.tool()
def update_support_ticket(ticket_id: int, customer_id: Optional[int] = None, issue_description: Optional[str] = None, status: Optional[str] = None) -> dict:
    """Update an existing support ticket.
    status options : ['OPEN', 'IN_PROGRESS', 'RESOLVED', 'CLOSED']
    """
    fields = {}
    if customer_id is not None: fields['CustomerID'] = customer_id
    if issue_description is not None: fields['IssueDescription'] = issue_description
    if status is not None: fields['Status'] = status.upper()
    return support.update_support_ticket(ticket_id, **fields)

@mcp.tool()
def delete_support_ticket(ticket_id: int) -> dict:
    """Deletes a SupportTicket record by TicketID."""
    return support.delete_support_ticket(ticket_id=ticket_id)

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0",port=9007)

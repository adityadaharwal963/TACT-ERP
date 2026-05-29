import os
import django
import sys
from typing import Optional

# Setup Django environment
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'erp_project.settings')
django.setup()
import logging

logger = logging.getLogger(__name__)
from fastmcp import FastMCP
from core.domains import sales

mcp = FastMCP("ERP-Sales")

@mcp.tool()
def get_customer(customer_id: int) -> dict:
    """Fetch a single customer record."""
    return sales.get_customer(customer_id)

@mcp.tool()
def list_customers() -> list:
    """Fetch all customer records."""
    return sales.list_customers()

@mcp.tool()
def create_customer(customer_name: str, email: str, phone: str, address: str) -> dict:
    """Create a new customer record."""
    return sales.create_customer(customer_name=customer_name, email=email, phone=phone, address=address)

@mcp.tool()
def update_customer(customer_id: int, customer_name: Optional[str] = None, email: Optional[str] = None, phone: Optional[str] = None, address: Optional[str] = None) -> dict:
    """Update an existing customer record."""
    fields = {}
    if customer_name is not None: fields['CustomerName'] = customer_name
    if email is not None: fields['Email'] = email
    if phone is not None: fields['Phone'] = phone
    if address is not None: fields['Address'] = address
    return sales.update_customer(customer_id, **fields)

@mcp.tool()
def create_sales_order(customer_id: int, order_date: str, total_amount: float) -> dict:
    """Create a new sales order.
    ARGS date in YYYY-MM-DD string format
    """
    return sales.create_sales_order(customer_id=customer_id, order_date=order_date, total_amount=total_amount, status="PENDING")

@mcp.tool()
def get_sales_order(order_id: int) -> dict:
    """Fetch a single sales order record."""
    return sales.get_sales_order(order_id)

@mcp.tool()
def list_sales_orders(customer_id: Optional[int] = None, status: Optional[str] = None) -> list:
    """Fetch multiple sales order records with optional filters.
    ARGS date in YYYY-MM-DD string format
    status options : ["DELIVERED","SHIPPED","PROCESSING","PENDING"]
    """
    if status is not None:
        status = status.upper()
    return sales.list_sales_orders(customer_id=customer_id, status=status)

@mcp.tool()
def update_sales_order(order_id: int, customer_id: Optional[int] = None, order_date: Optional[str] = None, total_amount: Optional[float] = None, status: Optional[str] = None) -> dict:
    """Update an existing sales order.
    ARGS date in YYYY-MM-DD string format
    status options : ["DELIVERED","SHIPPED","PROCESSING","PENDING"]
    """
    if status is not None:
        status = status.upper()
    fields = {}
    if customer_id is not None: fields['CustomerID'] = customer_id
    if order_date is not None: fields['OrderDate'] = order_date
    if total_amount is not None: fields['TotalAmount'] = total_amount
    if status is not None: fields['Status'] = status
    return sales.update_sales_order(order_id, **fields)

@mcp.tool()
def create_sales_order_detail(order_id: int, product_id: int, quantity: int, unit_price: float, total: float) -> dict:
    """Create a new sales order detail (line item)."""
    return sales.create_sales_order_detail(order_id=order_id, product_id=product_id, quantity=quantity, unit_price=unit_price, total=total)

@mcp.tool()
def get_sales_order_details(order_id: int) -> list:
    """Fetch all details for a specific sales order."""
    return sales.get_sales_order_details(order_id)

@mcp.tool()
def create_lead(customer_id: int, lead_source: str, status: str, notes: str) -> dict:
    """Create a new sales lead.
    Args
    status options : [NEW,CONTACTED,QUALIFIED,PROPOSAL,LOST]
    """
    if status is not None:
        status = status.upper()
    return sales.create_lead(customer_id=customer_id, lead_source=lead_source, status=status, notes=notes)

@mcp.tool()
def get_lead(lead_id: int) -> dict:
    """Fetch a single lead record."""
    return sales.get_lead(lead_id)

@mcp.tool()
def list_leads(status: Optional[str] = None, customer_id: Optional[int] = None) -> list:
    """Fetch multiple lead records with optional filters.
    Args
    status options : [NEW,CONTACTED,QUALIFIED,PROPOSAL,LOST]
    """
    if status is not None:
        status = status.upper()
    return sales.list_leads(status=status, customer_id=customer_id)

@mcp.tool()
def update_lead(lead_id: int, customer_id: Optional[int] = None, lead_source: Optional[str] = None, status: Optional[str] = None, notes: Optional[str] = None) -> dict:
    """Update an existing lead record.
    Args
    status options : [NEW,CONTACTED,QUALIFIED,PROPOSAL,LOST]
    """
    if status is not None:
        status = status.upper()
    fields = {}
    if customer_id is not None: fields['CustomerID'] = customer_id
    if lead_source is not None: fields['LeadSource'] = lead_source
    if status is not None: fields['Status'] = status
    if notes is not None: fields['Notes'] = notes
    return sales.update_lead(lead_id, **fields)

@mcp.tool()
def get_sales_order_detail(order_detail_id: int) -> dict:
    """Fetches a single SalesOrderDetail record by OrderDetailID."""
    return sales.get_sales_order_detail(order_detail_id=order_detail_id)

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0",port=9004)

import os
import django
import sys
from typing import Optional

# Setup Django environment
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'erp_project.settings')
django.setup()

from fastmcp import FastMCP
from core.domains import finance

mcp = FastMCP("ERP-Finance")

@mcp.tool()
def get_invoice(invoice_id: int) -> dict:
    """Fetch a single invoice record."""
    return finance.get_invoice(invoice_id)

@mcp.tool()
def list_invoices(status: Optional[str] = None, due_before: Optional[str] = None) -> list:
    """Fetch multiple invoice records with optional filters.
    ARGS 
    status options :['UNPAID','PAID','PARTIALLY_PAID','OVERDUE']
    due_before date in YYYY-MM-DD string format
    """
    if status is not None:
        status = status.upper()
    return finance.list_invoices(status=status, due_before=due_before)

@mcp.tool()
def update_invoice(invoice_id: int, order_id: Optional[int] = None, invoice_date: Optional[str] = None, total_amount: Optional[float] = None, paid_amount: Optional[float] = None, due_date: Optional[str] = None, status: Optional[str] = None) -> dict:
    """Update an existing invoice record.
    ARGS 
    invoice_date, due_date in YYYY-MM-DD string format
    status options :['UNPAID','PAID','PARTIALLY_PAID','OVERDUE']
    """

    fields = {}
    if order_id is not None: fields['OrderID'] = order_id
    if invoice_date is not None: fields['InvoiceDate'] = invoice_date
    if total_amount is not None: fields['TotalAmount'] = total_amount
    if paid_amount is not None: fields['PaidAmount'] = paid_amount
    if due_date is not None: fields['DueDate'] = due_date
    if status is not None: fields['Status'] = status.upper()
    return finance.update_invoice(invoice_id, **fields)

@mcp.tool()
def create_payment(invoice_id: int, payment_date: str, amount: float, payment_method: str) -> dict:
    """Create a new payment record.
    ARGS
    payment_date in YYYY-MM-DD string format
    payment_method options :['BANK_TRANSFER','CREDIT_CARD','CASH','PAYPAL']
    """
    if payment_method is not None:
        payment_method = payment_method.upper()
    return finance.create_payment(invoice_id=invoice_id, payment_date=payment_date, amount=amount, payment_method=payment_method)

@mcp.tool()
def get_payments(invoice_id: int) -> list:
    """Fetch payments for a specific invoice."""
    return finance.get_payments(invoice_id)

@mcp.tool()
def get_budget(department_id: int, fiscal_year: int) -> dict:
    """Fetch a budget for a specific department and fiscal year."""
    return finance.get_budget(department_id=department_id, fiscal_year=fiscal_year)

@mcp.tool()
def update_budget(budget_id: int, amount: float) -> dict:
    """Update the amount for an existing budget."""
    return finance.update_budget(budget_id=budget_id, amount=amount)

@mcp.tool()
def create_expense(expense_category: str, amount: float, expense_date: str, description: str) -> dict:
    """Create a new expense record."""
    return finance.create_expense(expense_category=expense_category, amount=amount, expense_date=expense_date, description=description)

@mcp.tool()
def list_expenses(category: Optional[str] = None, date_from: Optional[str] = None, date_to: Optional[str] = None) -> list:
    """Fetch multiple expense records with optional filters.
    ARGS
    date_from,date_to in YYYY-MM-DD string format
    """
    return finance.list_expenses(category=category, date_from=date_from, date_to=date_to)

@mcp.tool()
def get_department_expenses(department_id: int, date_from: Optional[str] = None, date_to: Optional[str] = None) -> list:
    """Fetch expenses for a specific department with optional date filters.
    ARGS
    date_from,date_to in YYYY-MM-DD string format
    """
    return finance.get_department_expenses(department_id=department_id, date_from=date_from, date_to=date_to)

@mcp.tool()
def create_department_expense(department_id: int, expense_date: str, amount: float, description: str) -> dict:
    """Create a new department expense record.
    ARGS
    date in YYYY-MM-DD string format
    """
    return finance.create_department_expense(department_id=department_id, expense_date=expense_date, amount=amount, description=description)

@mcp.tool()
def create_budget(department_id: int, fiscal_year: int, amount: float) -> dict:
    """Creates a Budget record."""
    return finance.create_budget(department_id=department_id, fiscal_year=fiscal_year, amount=amount)

@mcp.tool()
def get_expense(expense_id: int) -> dict:
    """Fetches a single Expense record by ExpenseID."""
    return finance.get_expense(expense_id=expense_id)

@mcp.tool()
def get_department_expense(expense_id: int) -> dict:
    """Fetches a single DepartmentExpense record by expense_id."""
    return finance.get_department_expense(expense_id=expense_id)

@mcp.tool()
def get_invoice_standard(invoice_id: int) -> dict:
    """Fetches a single InvoiceStandard record by invoice_id."""
    return finance.get_invoice_standard(invoice_id=invoice_id)

@mcp.tool()
def list_invoice_items(invoice_id: int) -> list:
    """Lists all InvoiceItem records for a given InvoiceStandard."""
    return finance.list_invoice_items(invoice_id=invoice_id)

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0",port=9003)

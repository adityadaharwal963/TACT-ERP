import os
import django
import sys
from typing import Optional

# Setup Django environment
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'erp_project.settings')
django.setup()

from fastmcp import FastMCP
from core.domains import hr

mcp = FastMCP("ERP-HR")

@mcp.tool()
def get_employee(employee_id: int) -> dict:
    """Fetch a single employee record."""
    return hr.get_employee(employee_id)

@mcp.tool()
def list_employees(department: Optional[str] = None, job_title: Optional[str] = None) -> list:
    """Fetch multiple employee records with optional filters."""
    return hr.list_employees(department=department, job_title=job_title)

@mcp.tool()
def update_employee(employee_id: int, first_name: Optional[str] = None, last_name: Optional[str] = None, email: Optional[str] = None, phone: Optional[str] = None, job_title: Optional[str] = None, department: Optional[str] = None, hire_date: Optional[str] = None, salary: Optional[float] = None) -> dict:
    """Update an existing employee record.
    Args
    date in YYYY-MM-DD string format
    """
    fields = {}
    if first_name is not None: fields['FirstName'] = first_name
    if last_name is not None: fields['LastName'] = last_name
    if email is not None: fields['Email'] = email
    if phone is not None: fields['Phone'] = phone
    if job_title is not None: fields['JobTitle'] = job_title
    if department is not None: fields['Department'] = department
    if hire_date is not None: fields['HireDate'] = hire_date
    if salary is not None: fields['Salary'] = salary
    return hr.update_employee(employee_id, **fields)

@mcp.tool()
def create_payroll(employee_id: int, salary: float, pay_date: str) -> dict:
    """Create a new payroll record.
    date in YYYY-MM-DD string format
    """
    return hr.create_payroll(employee_id=employee_id, salary=salary, pay_date=pay_date)

@mcp.tool()
def get_payroll(employee_id: int, month: Optional[str] = None) -> list:
    """Fetch payroll records for an employee, optionally filtered by month (YYYY-MM)."""
    return hr.get_payroll(employee_id=employee_id, month=month)

@mcp.tool()
def list_payrolls(pay_date: Optional[str] = None) -> list:
    """Fetch payroll records for all employees, optionally filtered by date.
    date in YYYY-MM-DD string format
    """
    return hr.list_payrolls(pay_date=pay_date)

@mcp.tool()
def create_expense_report(employee_id: int, report_date: str, total_amount: float) -> dict:
    """Create a new expense report.
    date in YYYY-MM-DD string format
    """
    return hr.create_expense_report(employee_id=employee_id, report_date=report_date, total_amount=total_amount)

@mcp.tool()
def get_expense_reports(employee_id: Optional[int] = None, month: Optional[str] = None) -> list:
    """Fetch expense reports, optionally filtered by employee and month. ARGS optionally filtered by month in YYYY-MM format."""
    return hr.get_expense_reports(employee_id=employee_id, month=month)

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0",port=9001)

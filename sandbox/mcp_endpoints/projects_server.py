import os
import django
import sys
from typing import Optional

# Setup Django environment
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'erp_project.settings')
django.setup()

from fastmcp import FastMCP
from core.domains import projects

mcp = FastMCP("ERP-Projects")

@mcp.tool()
def create_project(project_name: str, start_date: str, end_date: str, budget: float) -> dict:
    """Create a new project.
    ARGS 
    start_date,end_date in YYYY-MM-DD string format
    """
    return projects.create_project(project_name=project_name, start_date=start_date, end_date=end_date, budget=budget,status="PLANNED")

@mcp.tool()
def get_project(project_id: int) -> dict:
    """Fetch a single project record."""
    return projects.get_project(project_id)

@mcp.tool()
def list_projects(status: Optional[str] = None) -> list:
    """Fetch multiple project records with optional filters. 
    status options : ['IN_PROGRESS','PENDING','COMPLETED']"""
    if status is not None:
        status=status.upper()
    return projects.list_projects(status=status)

@mcp.tool()
def update_project(project_id: int, project_name: Optional[str] = None, start_date: Optional[str] = None, end_date: Optional[str] = None, budget: Optional[float] = None, status: Optional[str] = None) -> dict:
    """Update an existing project record.
    Args:
    start_date in YYYY-MM-DD string format
    end_date in YYYY-MM-DD string format
    status options:['IN_PROGRESS','PENDING','COMPLETED']
    """
    fields = {}
    if project_name is not None: fields['ProjectName'] = project_name
    if start_date is not None: fields['StartDate'] = start_date
    if end_date is not None: fields['EndDate'] = end_date
    if budget is not None: fields['Budget'] = budget
    if status is not None: fields['Status'] = status.upper()
    return projects.update_project(project_id, **fields)

@mcp.tool()
def create_task(project_id: int, assigned_to: int, task_name: str, start_date: str, due_date: str) -> dict:
    """Create a new task.
    Args
    start_date in YYYY-MM-DD string format
    due_date in YYYY-MM-DD string format
    """

    return projects.create_task(project_id=project_id, assigned_to=assigned_to, task_name=task_name, start_date=start_date, due_date=due_date, status='PENDING')

@mcp.tool()
def get_task(task_id: int) -> dict:
    """Fetch a single task record."""
    return projects.get_task(task_id)

@mcp.tool()
def list_tasks(project_id: Optional[int] = None, assigned_to: Optional[int] = None, status: Optional[str] = None) -> list:
    """Fetch multiple task records with optional filters.
    Args
    assigned_to: employee_id
    status options:['IN_PROGRESS','PENDING','COMPLETED']
    """
    if status is not None:
        status = status.upper()
    return projects.list_tasks(project_id=project_id, assigned_to=assigned_to, status=status)

@mcp.tool()
def update_task(task_id: int, project_id: Optional[int] = None, assigned_to: Optional[int] = None, task_name: Optional[str] = None, start_date: Optional[str] = None, due_date: Optional[str] = None, status: Optional[str] = None) -> dict:
    """Update an existing task record.
    Args
    assigned_to: employee_id
    start_date in YYYY-MM-DD string format
    due_date in YYYY-MM-DD string format
    status options:['IN_PROGRESS','PENDING','COMPLETED']
    """
    fields = {}
    if project_id is not None: fields['ProjectID'] = project_id
    if assigned_to is not None: fields['AssignedTo'] = assigned_to
    if task_name is not None: fields['TaskName'] = task_name
    if start_date is not None: fields['StartDate'] = start_date
    if due_date is not None: fields['DueDate'] = due_date
    if status is not None: fields['Status'] = status.upper()
    return projects.update_task(task_id, **fields)

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0",port=9002)

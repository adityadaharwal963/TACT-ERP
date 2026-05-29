import os
import django
import sys
from typing import Optional

# Setup Django environment
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'erp_project.settings')
django.setup()

from fastmcp import FastMCP
from core.domains import auth

mcp = FastMCP("ERP-Auth")

@mcp.tool()
def get_user(user_id: int) -> dict:
    """Fetch a single user record."""
    return auth.get_user(user_id)

@mcp.tool()
def list_users(role: Optional[str] = None) -> list:
    """Fetch multiple user records with optional filters."""
    return auth.list_users(role=role)

@mcp.tool()
def create_user(username: str, password_hash: str, email: str, role: str) -> dict:
    """Create a new user record."""
    return auth.create_user(username=username, password_hash=password_hash, email=email, role=role)

@mcp.tool()
def update_user(user_id: int, username: Optional[str] = None, password_hash: Optional[str] = None, email: Optional[str] = None, role: Optional[str] = None) -> dict:
    """Update an existing user record."""
    fields = {}
    if username is not None: fields['Username'] = username
    if password_hash is not None: fields['PasswordHash'] = password_hash
    if email is not None: fields['Email'] = email
    if role is not None: fields['Role'] = role
    return auth.update_user(user_id, **fields)

@mcp.tool()
def list_user_roles() -> list:
    """Fetch all user roles."""
    return auth.list_user_roles()

@mcp.tool()
def assign_permission(role_id: int, permission_name: str) -> dict:
    """Assign a permission to a user role.
    Args:
    permission options : ['VIEW_ALL_DATA','EDIT_ALL_DATA','DELETE_ALL_DATA','MANAGE_USERS','VIEW_PROJECTS','EDIT_PROJECTS','APPROVE_TASKS','VIEW_CUSTOMERS','CREATE_LEADS','CREATE_SALES_ORDERS','VIEW_EMPLOYEES','MANAGE_PAYROLL','VIEW_BUDGETS','EDIT_INVOICES','MANAGE_PAYMENTS']
    """
    permission_name = permission_name.upper()
    return auth.assign_permission(role_id=role_id, permission_name=permission_name)

@mcp.tool()
def list_permissions(role_id: int) -> list:
    """Fetch all permissions assigned to a role."""
    return auth.list_permissions(role_id)

@mcp.tool()
def revoke_permission(permission_id: int) -> dict:
    """Revoke a previously assigned permission."""
    return auth.revoke_permission(permission_id)

@mcp.tool()
def create_audit_log(user_id: int, action: str) -> dict:
    """Create an audit log entry."""
    return auth.create_audit_log(user_id=user_id, action=action)

@mcp.tool()
def get_audit_logs(user_id: Optional[int] = None, action: Optional[str] = None) -> list:
    """Fetch audit logs with optional filters."""
    return auth.get_audit_logs(user_id=user_id, action=action)

@mcp.tool()
def create_system_report(report_name: str) -> dict:
    """Create a new system report entry."""
    return auth.create_system_report(report_name=report_name)

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0",port=9008)

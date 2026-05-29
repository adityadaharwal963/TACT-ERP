from typing import Dict, Any

# ─── Ollama ───────────────────────────────────────────────────────────────────
OLLAMA_BASE_URL = "http://localhost:11434"
OLLAMA_MODEL    = "gemma4:e4b"   # must support tool-calling for structured output
OLLAMA_TEMPERATURE = 0

# ─── MCP Servers ──────────────────────────────────────────────────────────────
MCP_SERVERS: Dict[str, str] = {
    "hr":          "http://localhost:9001/mcp",
    "project":     "http://localhost:9002/mcp",
    "finance":     "http://localhost:9003/mcp",
    "sales":       "http://localhost:9004/mcp",
    "procurement": "http://localhost:9005/mcp",
    "inventory":   "http://localhost:9006/mcp",
    "support":     "http://localhost:9007/mcp",
    "auth":        "http://localhost:9008/mcp",
    "skill":       "http://localhost:9010/mcp",   # router-only, not a domain agent
}

# ─── Domain Registry ──────────────────────────────────────────────────────────
# "skill" MCP is excluded — used only by router for capability lookup
DOMAIN_REGISTRY: Dict[str, Dict[str, Any]] = {
    "hr": {
        "mcp_key": "hr",
        "description": "Employee, Payroll, ExpenseReport",
        "capabilities": ["get_employee", "list_employees","update_employee","create_payroll","get_payroll","list_payrolls","create_expense_report","get_expense_reports"],
    },
    "project": {
        "mcp_key": "project",
        "description": "Project, Task",
        "capabilities": ["create_project", "get_project",
                         "list_projects", "update_project","create_task","get_task","list_tasks","update_task"],
    },
    "finance": {
        "mcp_key": "finance",
        "description": "Invoice, Payment, Budget, Expense, DepartmentExpense",
        "capabilities": ["get_invoice", "list_invoices","update_invoice","create_payment"
                         "get_payments", "get_budget", "update_budget","create_expense","list_expenses","get_department_expenses","create_department_expense","create_budget","get_expense","get_department_expense","get_invoice_standard","list_invoice_items"],
    },
    "sales": {
        "mcp_key": "sales",
        "description": "SalesOrder, Customer, Lead",
        "capabilities": ["get_customer", "list_customers", "create_customer",
                         "update_customer", "create_sales_order","get_sales_order","list_sales_orders","update_sales_order","create_sales_order_detail","get_sales_order_details","create_lead","get_lead","list_leads","update_lead","get_sales_order_detail"],
    },
    "procurement": {
        "mcp_key": "procurement",
        "description": "PurchaseOrder, Supplier, VendorOrderDetail",
        "capabilities": ["get_supplier", "list_suppliers", "create_purchase_order",
                         "get_purchase_order", "list_purchase_orders","update_purchase_order","create_purchase_order_detail","get_purchase_order_details","get_vendor_order_detail","list_vendor_order_details"],
    },
    "inventory": {
        "mcp_key": "inventory",
        "description": "Product, ProductCategory, StockMovement",
        "capabilities": ["get_product", "list_products", "update_product",
                         "get_product_category", "list_product_categories","create_stock_movement","get_stock_movements"]
    },
    "support": {
        "mcp_key": "support",
        "description": "SupportTicket",
        "capabilities": ["create_support_ticket", "get_support_ticket", "list_support_tickets",
                         "update_support_ticket", "delete_support_ticket"],
    },
    "auth": {
        "mcp_key": "auth",
        "description": "User, UserRole, UserPermission, AuditLog, SystemReport",
        "capabilities": ["get_user", "list_users",
                         "create_user", "update_user","list_user_roles","assign_permission","list_permissions","revoke_permission","create_audit_log","get_audit_logs","create_system_report"]
    },
    "general": {
        "mcp_key": None,
        "description": "General knowledge, greetings, simple facts, small talk — no tools needed",
        "capabilities":[]
    },
}


# ─── Graph Settings ────────────────────────────────────────────────────────────
MAX_ITERATIONS = 20   # safety limit to prevent infinite loops
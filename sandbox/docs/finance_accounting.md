# Finance & Accounting APIs

This document defines the application programming interfaces (APIs) for this domain, formatted according to the Model Context Protocol (MCP) standard.

## 1. finance_list_invoices
```json
{
  "name": "finance_list_invoices",
  "description": "Retrieve a paginated list of invoices, filterable by status, order, or date range.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "page": {
        "type": "integer",
        "default": 1
      },
      "limit": {
        "type": "integer",
        "default": 20
      },
      "status": {
        "type": "string",
        "description": "Optional: Filter by invoice status (e.g., UNPAID, PAID, OVERDUE, CANCELLED)"
      },
      "order_id": {
        "type": "integer",
        "description": "Optional: Filter invoices linked to a specific Sales Order"
      },
      "due_before": {
        "type": "string",
        "format": "date",
        "description": "Optional: Find invoices due before this date"
      }
    }
  }
}
```

## 2. finance_get_invoice
```json
{
  "name": "finance_get_invoice",
  "description": "Retrieve full details of a specific invoice, including its line items.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "invoice_id": {
        "type": "integer",
        "description": "Primary Key: Unique ID of the Invoice"
      }
    },
    "required": [
      "invoice_id"
    ]
  }
}
```

## 3. finance_update_invoice_status
```json
{
  "name": "finance_update_invoice_status",
  "description": "Update the status of an existing invoice (e.g., marking it as PAID or OVERDUE).",
  "inputSchema": {
    "type": "object",
    "properties": {
      "invoice_id": {
        "type": "integer",
        "description": "ID of the invoice to update"
      },
      "status": {
        "type": "string",
        "description": "The new status applied to the invoice"
      }
    },
    "required": [
      "invoice_id",
      "status"
    ]
  }
}
```

## 4. finance_list_payments
```json
{
  "name": "finance_list_payments",
  "description": "Retrieve a paginated ledger of received payments.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "page": {
        "type": "integer",
        "default": 1
      },
      "limit": {
        "type": "integer",
        "default": 50
      },
      "invoice_id": {
        "type": "integer",
        "description": "Optional: Filter payments by a specific invoice"
      },
      "start_date": {
        "type": "string",
        "format": "date-time"
      },
      "end_date": {
        "type": "string",
        "format": "date-time"
      }
    }
  }
}
```

## 5. finance_record_payment
```json
{
  "name": "finance_record_payment",
  "description": "Record a new payment receipt against a specific invoice, updating its paid amount.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "invoice_id": {
        "type": "integer",
        "description": "ID of the invoice being paid"
      },
      "amount": {
        "type": "number",
        "description": "Amount collected in this transaction"
      },
      "payment_method": {
        "type": "string",
        "description": "Method of payment (e.g., CREDIT_CARD, WIRE_TRANSFER)"
      },
      "payment_date": {
        "type": "string",
        "format": "date-time",
        "description": "When the payment was received"
      }
    },
    "required": [
      "invoice_id",
      "amount",
      "payment_method",
      "payment_date"
    ]
  }
}
```

## 6. finance_list_budgets
```json
{
  "name": "finance_list_budgets",
  "description": "Retrieve a list of allocated budgets per department.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "fiscal_year": {
        "type": "integer",
        "description": "Optional: Filter budgets by fiscal year (e.g., 2026)"
      },
      "department_id": {
        "type": "integer",
        "description": "Optional: Filter by specific department"
      },
      "page": {
        "type": "integer",
        "default": 1
      },
      "limit": {
        "type": "integer",
        "default": 20
      }
    }
  }
}
```

## 7. finance_allocate_budget
```json
{
  "name": "finance_allocate_budget",
  "description": "Allocate or update a budget amount for a specific department and fiscal year.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "department_id": {
        "type": "integer",
        "description": "ID of the department receiving the budget"
      },
      "fiscal_year": {
        "type": "integer",
        "description": "The fiscal year for this budget"
      },
      "amount": {
        "type": "number",
        "description": "Total allocated budget amount"
      }
    },
    "required": [
      "department_id",
      "fiscal_year",
      "amount"
    ]
  }
}
```

## 8. finance_list_expenses
```json
{
  "name": "finance_list_expenses",
  "description": "Retrieve a paginated list of company expenses.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "page": {
        "type": "integer",
        "default": 1
      },
      "limit": {
        "type": "integer",
        "default": 50
      },
      "department_id": {
        "type": "integer",
        "description": "Optional: Filter expenses by department"
      },
      "expense_category": {
        "type": "string",
        "description": "Optional: Filter by category (e.g., TRAVEL, OFFICE_SUPPLIES)"
      }
    }
  }
}
```

## 9. finance_list_expense_reports
```json
{
  "name": "finance_list_expense_reports",
  "description": "Retrieve employee expense reports, useful for accounts payable approvals.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "employee_id": {
        "type": "integer",
        "description": "Optional: Filter reports by submitting employee"
      },
      "page": {
        "type": "integer",
        "default": 1
      },
      "limit": {
        "type": "integer",
        "default": 20
      }
    }
  }
}
```

## 10. finance_list_payroll_records
```json
{
  "name": "finance_list_payroll_records",
  "description": "Retrieve payroll records/disbursements with pagination and date filtering.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "employee_id": {
        "type": "integer",
        "description": "Optional: Filter payroll records for a specific employee"
      },
      "start_date": {
        "type": "string",
        "format": "date",
        "description": "Optional: Filter pay dates from this date"
      },
      "end_date": {
        "type": "string",
        "format": "date",
        "description": "Optional: Filter pay dates up to this date"
      },
      "page": {
        "type": "integer",
        "default": 1
      },
      "limit": {
        "type": "integer",
        "default": 50
      }
    }
  }
}
```

## 11. analytics_get_budget_utilization
```json
{
  "name": "analytics_get_budget_utilization",
  "description": "Generate a report comparing department budgets against actual expenses for a given fiscal year.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "fiscal_year": {
        "type": "integer",
        "description": "The fiscal year to analyze (e.g., 2026)"
      },
      "department_id": {
        "type": "integer",
        "description": "Optional: Filter by a specific department ID"
      }
    },
    "required": [
      "fiscal_year"
    ]
  }
}
```


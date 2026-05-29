# Sales & Customer Relationship Management (CRM) APIs

This document defines the application programming interfaces (APIs) for this domain, formatted according to the Model Context Protocol (MCP) standard.

## 1. analytics_get_revenue_summary
```json
{
  "name": "analytics_get_revenue_summary",
  "description": "Generate a summary of sales revenue within a date range, grouped by time intervals (e.g., daily, monthly).",
  "inputSchema": {
    "type": "object",
    "properties": {
      "start_date": {
        "type": "string",
        "format": "date",
        "description": "Start date for the report (YYYY-MM-DD)"
      },
      "end_date": {
        "type": "string",
        "format": "date",
        "description": "End date for the report (YYYY-MM-DD)"
      },
      "group_by": {
        "type": "string",
        "enum": [
          "DAY",
          "WEEK",
          "MONTH",
          "QUARTER",
          "YEAR"
        ],
        "description": "Time interval to group the revenue data by",
        "default": "MONTH"
      },
      "status_filter": {
        "type": "string",
        "description": "Optional: Only include orders with this status (e.g., COMPLETED)"
      }
    },
    "required": [
      "start_date",
      "end_date"
    ]
  }
}
```

## 2. analytics_get_lead_conversion_metrics
```json
{
  "name": "analytics_get_lead_conversion_metrics",
  "description": "Retrieve a summary count of sales leads grouped by their current status (e.g., NEW, CONTACTED, CONVERTED).",
  "inputSchema": {
    "type": "object",
    "properties": {
      "start_date": {
        "type": "string",
        "format": "date",
        "description": "Optional: Filter by when the lead was created"
      },
      "end_date": {
        "type": "string",
        "format": "date"
      }
    }
  }
}
```

## 3. analytics_get_support_ticket_summary
```json
{
  "name": "analytics_get_support_ticket_summary",
  "description": "Retrieve an aggregated summary of support tickets grouped by status (OPEN, CLOSED, PENDING).",
  "inputSchema": {
    "type": "object",
    "properties": {
      "start_date": {
        "type": "string",
        "format": "date"
      },
      "end_date": {
        "type": "string",
        "format": "date"
      },
      "customer_id": {
        "type": "integer",
        "description": "Optional: Filter metrics for a specific customer"
      }
    }
  }
}
```

## 4. crm_list_customers
```json
{
  "name": "crm_list_customers",
  "description": "Retrieve a paginated list of customers.",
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
      "search_query": {
        "type": "string",
        "description": "Optional: Search by name, email, or phone"
      }
    }
  }
}
```

## 5. crm_get_customer
```json
{
  "name": "crm_get_customer",
  "description": "Retrieve customer details using their Customer ID or Email address.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "customer_id": {
        "type": "integer",
        "description": "Primary Key: Unique ID of the customer"
      },
      "email": {
        "type": "string",
        "format": "email",
        "description": "Unique Key: Customer's email address"
      }
    }
  }
}
```

## 6. crm_create_customer
```json
{
  "name": "crm_create_customer",
  "description": "Create a new customer profile in the CRM.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "customer_name": {
        "type": "string",
        "maxLength": 100,
        "description": "Full name or company name of the customer"
      },
      "email": {
        "type": "string",
        "maxLength": 100,
        "format": "email"
      },
      "phone": {
        "type": "string",
        "maxLength": 20
      },
      "address": {
        "type": "string",
        "description": "Physical or billing address"
      }
    },
    "required": [
      "customer_name"
    ]
  }
}
```

## 7. crm_update_customer
```json
{
  "name": "crm_update_customer",
  "description": "Update specific fields of an existing customer record.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "customer_id": {
        "type": "integer",
        "description": "ID of the customer to update"
      },
      "customer_name": {
        "type": "string",
        "maxLength": 100
      },
      "email": {
        "type": "string",
        "maxLength": 100,
        "format": "email"
      },
      "phone": {
        "type": "string",
        "maxLength": 20
      },
      "address": {
        "type": "string"
      }
    },
    "required": [
      "customer_id"
    ]
  }
}
```

## 8. crm_get_customer_orders
```json
{
  "name": "crm_get_customer_orders",
  "description": "Retrieve all Sales Orders associated with a specific customer.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "customer_id": {
        "type": "integer",
        "description": "ID of the customer"
      },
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
        "description": "Optional: Filter orders by status (e.g., PENDING, SHIPPED)"
      }
    },
    "required": [
      "customer_id"
    ]
  }
}
```

## 9. crm_get_customer_tickets
```json
{
  "name": "crm_get_customer_tickets",
  "description": "Retrieve all Support Tickets submitted by or associated with a specific customer.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "customer_id": {
        "type": "integer",
        "description": "ID of the customer"
      },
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
        "description": "Optional: Filter tickets by status (e.g., OPEN, CLOSED)"
      }
    },
    "required": [
      "customer_id"
    ]
  }
}
```

## 10. crm_get_customer_leads
```json
{
  "name": "crm_get_customer_leads",
  "description": "Retrieve all sales Leads linked to a specific customer.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "customer_id": {
        "type": "integer",
        "description": "ID of the customer"
      },
      "status": {
        "type": "string",
        "description": "Optional: Filter leads by status"
      }
    },
    "required": [
      "customer_id"
    ]
  }
}
```

## 11. sales_create_order
```json
{
  "name": "sales_create_order",
  "description": "Create a new sales order and its line items in a single transaction.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "customer_id": {
        "type": "integer",
        "description": "ID of the customer placing the order"
      },
      "order_date": {
        "type": "string",
        "format": "date-time"
      },
      "status": {
        "type": "string",
        "default": "PENDING"
      },
      "items": {
        "type": "array",
        "description": "List of products in the order",
        "items": {
          "type": "object",
          "properties": {
            "product_id": {
              "type": "integer"
            },
            "quantity": {
              "type": "integer",
              "minimum": 1
            },
            "unit_price": {
              "type": "number"
            }
          },
          "required": [
            "product_id",
            "quantity",
            "unit_price"
          ]
        }
      }
    },
    "required": [
      "customer_id",
      "items"
    ]
  }
}
```

## 12. sales_list_invoices
```json
{
  "name": "sales_list_invoices",
  "description": "Retrieve invoices with pagination and status filters.",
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
        "enum": [
          "UNPAID",
          "PAID",
          "OVERDUE",
          "VOID"
        ],
        "description": "Filter by invoice status"
      },
      "customer_id": {
        "type": "integer",
        "description": "Filter invoices by customer"
      }
    }
  }
}
```

## 13. sales_list_orders
```json
{
  "name": "sales_list_orders",
  "description": "Retrieve a paginated list of sales orders, filterable by customer, status, or date range.",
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
      "customer_id": {
        "type": "integer",
        "description": "Optional: Filter by specific customer"
      },
      "status": {
        "type": "string",
        "description": "Optional: Filter by order status (e.g., PENDING, SHIPPED, DELIVERED)"
      },
      "start_date": {
        "type": "string",
        "format": "date",
        "description": "Optional: Filter orders from this date"
      },
      "end_date": {
        "type": "string",
        "format": "date",
        "description": "Optional: Filter orders up to this date"
      }
    }
  }
}
```

## 14. sales_get_order
```json
{
  "name": "sales_get_order",
  "description": "Retrieve full details of a specific sales order, including its nested line items (SalesOrderDetails).",
  "inputSchema": {
    "type": "object",
    "properties": {
      "order_id": {
        "type": "integer",
        "description": "Primary Key: Unique ID of the Sales Order"
      }
    },
    "required": [
      "order_id"
    ]
  }
}
```

## 15. sales_update_order_status
```json
{
  "name": "sales_update_order_status",
  "description": "Update the status of an existing sales order.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "order_id": {
        "type": "integer",
        "description": "ID of the order to update"
      },
      "status": {
        "type": "string",
        "description": "New status for the order"
      }
    },
    "required": [
      "order_id",
      "status"
    ]
  }
}
```

## 16. sales_generate_invoice
```json
{
  "name": "sales_generate_invoice",
  "description": "Generate a new invoice tied to a specific Sales Order.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "order_id": {
        "type": "integer",
        "description": "ID of the Sales Order being invoiced"
      },
      "due_date": {
        "type": "string",
        "format": "date",
        "description": "Date by which the invoice should be paid"
      },
      "total_amount": {
        "type": "number",
        "description": "Total amount to be billed"
      }
    },
    "required": [
      "order_id",
      "due_date",
      "total_amount"
    ]
  }
}
```

## 17. sales_record_payment
```json
{
  "name": "sales_record_payment",
  "description": "Record a customer payment made against a specific Invoice.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "invoice_id": {
        "type": "integer",
        "description": "ID of the Invoice being paid"
      },
      "amount": {
        "type": "number",
        "description": "Amount paid in this transaction"
      },
      "payment_method": {
        "type": "string",
        "description": "Method of payment (e.g., CREDIT_CARD, WIRE_TRANSFER, CASH)"
      },
      "payment_date": {
        "type": "string",
        "format": "date-time"
      }
    },
    "required": [
      "invoice_id",
      "amount",
      "payment_method"
    ]
  }
}
```

## 18. sales_get_order_details
```json
{
  "name": "sales_get_order_details",
  "description": "Retrieve a specific sales order, including its status, totals, and nested line items.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "order_id": {
        "type": "integer",
        "description": "Primary Key: Unique ID of the Sales Order"
      }
    },
    "required": [
      "order_id"
    ]
  }
}
```

## 19. crm_get_support_ticket
```json
{
  "name": "crm_get_support_ticket",
  "description": "Retrieve details of a specific customer support ticket.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "ticket_id": {
        "type": "integer",
        "description": "Primary Key: Unique ID of the support ticket"
      }
    },
    "required": [
      "ticket_id"
    ]
  }
}
```

## 20. sales_get_orders_by_date
```json
{
  "name": "sales_get_orders_by_date",
  "description": "Retrieve sales orders created between a specific start and end date.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "start_date": {
        "type": "string",
        "format": "date-time",
        "description": "Start timestamp (ISO 8601)"
      },
      "end_date": {
        "type": "string",
        "format": "date-time",
        "description": "End timestamp (ISO 8601)"
      },
      "status": {
        "type": "string",
        "description": "Optional: Filter by order status (e.g., COMPLETED, PENDING)"
      },
      "customer_id": {
        "type": "integer",
        "description": "Optional: Filter by a specific customer"
      },
      "page": {
        "type": "integer",
        "default": 1
      },
      "limit": {
        "type": "integer",
        "default": 50
      }
    },
    "required": [
      "start_date",
      "end_date"
    ]
  }
}
```

## 21. sales_get_payments_by_date
```json
{
  "name": "sales_get_payments_by_date",
  "description": "Retrieve received payments within a specified date and time range.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "start_date": {
        "type": "string",
        "format": "date-time",
        "description": "Start timestamp (ISO 8601)"
      },
      "end_date": {
        "type": "string",
        "format": "date-time",
        "description": "End timestamp (ISO 8601)"
      },
      "payment_method": {
        "type": "string",
        "description": "Optional: Filter by payment method (e.g., CREDIT_CARD, BANK_TRANSFER)"
      },
      "page": {
        "type": "integer",
        "default": 1
      },
      "limit": {
        "type": "integer",
        "default": 100
      }
    },
    "required": [
      "start_date",
      "end_date"
    ]
  }
}
```


Enterprise System Date Range APIs (MCP Format)This document defines the application programming interfaces (APIs) specifically designed for querying records within specific timeframes. These endpoints are crucial for generating reports, analyzing trends, and filtering historical data based on start_date and end_date parameters.These tools are formatted according to the Model Context Protocol (MCP) standard and include standard pagination parameters.1. Human Resources (HR) & Payroll Domain1.1 hr_get_expenses_by_dateRetrieve company or employee expenses recorded within a specific timeframe.{
  "name": "hr_get_expenses_by_date",
  "description": "Retrieve expenses logged between a specific start and end date.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "start_date": { "type": "string", "format": "date", "description": "Beginning of the date range (YYYY-MM-DD)" },
      "end_date": { "type": "string", "format": "date", "description": "End of the date range (YYYY-MM-DD)" },
      "expense_category": { "type": "string", "description": "Optional: Filter by a specific expense category" },
      "page": { "type": "integer", "default": 1 },
      "limit": { "type": "integer", "default": 50 }
    },
    "required": ["start_date", "end_date"]
  }
}
1.2 hr_get_tasks_due_in_rangeFind tasks that have a DueDate falling within a specified period.{
  "name": "hr_get_tasks_due_in_range",
  "description": "Retrieve project tasks that are due within a specific date range.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "start_date": { "type": "string", "format": "date", "description": "Start of the due date range (YYYY-MM-DD)" },
      "end_date": { "type": "string", "format": "date", "description": "End of the due date range (YYYY-MM-DD)" },
      "project_id": { "type": "integer", "description": "Optional: Filter by specific project" },
      "status": { "type": "string", "description": "Optional: Filter by task status" },
      "page": { "type": "integer", "default": 1 },
      "limit": { "type": "integer", "default": 50 }
    },
    "required": ["start_date", "end_date"]
  }
}
2. Inventory & Product Management Domain2.1 inventory_get_stock_movements_by_dateAnalyze inventory flow (IN/OUT) over a specific period.{
  "name": "inventory_get_stock_movements_by_date",
  "description": "Retrieve stock movements (adjustments, receipts, shipments) within a specified date and time range.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "start_date": { "type": "string", "format": "date-time", "description": "Start timestamp (ISO 8601)" },
      "end_date": { "type": "string", "format": "date-time", "description": "End timestamp (ISO 8601)" },
      "product_id": { "type": "integer", "description": "Optional: Filter movements for a specific product" },
      "movement_type": { "type": "string", "description": "Optional: Filter by IN, OUT, etc." },
      "page": { "type": "integer", "default": 1 },
      "limit": { "type": "integer", "default": 100 }
    },
    "required": ["start_date", "end_date"]
  }
}
3. Sales & CRM Domain3.1 sales_get_orders_by_dateFetch sales orders placed during a specific timeframe for revenue reporting.{
  "name": "sales_get_orders_by_date",
  "description": "Retrieve sales orders created between a specific start and end date.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "start_date": { "type": "string", "format": "date-time", "description": "Start timestamp (ISO 8601)" },
      "end_date": { "type": "string", "format": "date-time", "description": "End timestamp (ISO 8601)" },
      "status": { "type": "string", "description": "Optional: Filter by order status (e.g., COMPLETED, PENDING)" },
      "customer_id": { "type": "integer", "description": "Optional: Filter by a specific customer" },
      "page": { "type": "integer", "default": 1 },
      "limit": { "type": "integer", "default": 50 }
    },
    "required": ["start_date", "end_date"]
  }
}
3.2 sales_get_payments_by_dateRetrieve payment transactions processed within a date range.{
  "name": "sales_get_payments_by_date",
  "description": "Retrieve received payments within a specified date and time range.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "start_date": { "type": "string", "format": "date-time", "description": "Start timestamp (ISO 8601)" },
      "end_date": { "type": "string", "format": "date-time", "description": "End timestamp (ISO 8601)" },
      "payment_method": { "type": "string", "description": "Optional: Filter by payment method (e.g., CREDIT_CARD, BANK_TRANSFER)" },
      "page": { "type": "integer", "default": 1 },
      "limit": { "type": "integer", "default": 100 }
    },
    "required": ["start_date", "end_date"]
  }
}
4. Purchasing & Supply Chain Domain4.1 procurement_get_purchase_orders_by_dateFetch purchase orders issued to suppliers during a specific period.{
  "name": "procurement_get_purchase_orders_by_date",
  "description": "Retrieve purchase orders generated between a start and end date.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "start_date": { "type": "string", "format": "date-time", "description": "Start timestamp (ISO 8601)" },
      "end_date": { "type": "string", "format": "date-time", "description": "End timestamp (ISO 8601)" },
      "supplier_id": { "type": "integer", "description": "Optional: Filter by a specific supplier" },
      "status": { "type": "string", "description": "Optional: Filter by PO status" },
      "page": { "type": "integer", "default": 1 },
      "limit": { "type": "integer", "default": 50 }
    },
    "required": ["start_date", "end_date"]
  }
}
5. System Administration & Auditing Domain5.1 admin_get_audit_logs_by_dateRetrieve system audit trails for a specific window of time (essential for security reviews).{
  "name": "admin_get_audit_logs_by_date",
  "description": "Retrieve system audit logs and user actions within a specified date/time range.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "start_date": { "type": "string", "format": "date-time", "description": "Start timestamp (ISO 8601)" },
      "end_date": { "type": "string", "format": "date-time", "description": "End timestamp (ISO 8601)" },
      "user_id": { "type": "integer", "description": "Optional: Isolate logs to a specific user" },
      "page": { "type": "integer", "default": 1 },
      "limit": { "type": "integer", "default": 200 }
    },
    "required": ["start_date", "end_date"]
  }
}

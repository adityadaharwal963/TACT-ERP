Enterprise System API Documentation (MCP Format)This document defines the application programming interfaces (APIs) for the enterprise system, structured as Model Context Protocol (MCP) Tools. These definitions allow AI agents and external clients to interact programmatically with the database schema.Design StandardsPagination: All listing/collection endpoints implement cursor or offset-based pagination using page and limit.Standardized Responses: Implied responses include standard metadata (e.g., totalCount, totalPages, currentPage).Format: Adheres to the MCP inputSchema JSON Schema specification.1. Human Resources (HR) & Payroll DomainAPIs related to Employee management, Tasks, Payroll, and Expenses.1.1 hr_list_employeesRetrieves a paginated list of employees.{
  "name": "hr_list_employees",
  "description": "Retrieve a paginated list of employees with optional department filtering.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "page": { "type": "integer", "description": "Page number for pagination", "default": 1, "minimum": 1 },
      "limit": { "type": "integer", "description": "Number of records per page", "default": 20, "maximum": 100 },
      "department": { "type": "string", "description": "Optional: Filter by department name" },
      "jobTitle": { "type": "string", "description": "Optional: Filter by job title" }
    }
  }
}
1.2 hr_get_employee_payrollRetrieves payroll history for a specific employee.{
  "name": "hr_get_employee_payroll",
  "description": "Retrieve the payroll history for a specific employee ID.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "employee_id": { "type": "integer", "description": "Unique identifier of the employee" },
      "page": { "type": "integer", "default": 1 },
      "limit": { "type": "integer", "default": 12 }
    },
    "required": ["employee_id"]
  }
}
1.3 hr_submit_expense_reportCreates a new expense report for an employee.{
  "name": "hr_submit_expense_report",
  "description": "Create a new expense report for an employee.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "employee_id": { "type": "integer", "description": "ID of the employee submitting the report" },
      "report_date": { "type": "string", "format": "date", "description": "Date of the report (YYYY-MM-DD)" },
      "total_amount": { "type": "number", "description": "Total amount requested" }
    },
    "required": ["employee_id", "report_date", "total_amount"]
  }
}
2. Inventory & Product Management DomainAPIs for managing products, categories, and stock levels.2.1 inventory_list_productsRetrieves a catalog of products.{
  "name": "inventory_list_products",
  "description": "Retrieve a paginated catalog of products, filterable by category and supplier.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "page": { "type": "integer", "default": 1 },
      "limit": { "type": "integer", "default": 50 },
      "category_id": { "type": "integer", "description": "Optional: Filter by product category ID" },
      "supplier_id": { "type": "integer", "description": "Optional: Filter by supplier ID" }
    }
  }
}
2.2 inventory_record_stock_movementRecords an IN or OUT movement for a product's stock.{
  "name": "inventory_record_stock_movement",
  "description": "Record a change in inventory levels (IN/OUT) for a specific product.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "product_id": { "type": "integer", "description": "ID of the product" },
      "quantity_change": { "type": "integer", "description": "Amount to adjust. Use positive for IN, negative for OUT" },
      "movement_type": { "type": "string", "enum": ["IN", "OUT", "ADJUSTMENT", "RETURN"], "description": "Classification of the movement" }
    },
    "required": ["product_id", "quantity_change", "movement_type"]
  }
}
3. Sales & CRM DomainAPIs dealing with Customers, Leads, Sales Orders, and Invoices.3.1 crm_list_customersRetrieves the customer database.{
  "name": "crm_list_customers",
  "description": "Retrieve a paginated list of customers.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "page": { "type": "integer", "default": 1 },
      "limit": { "type": "integer", "default": 20 },
      "search_query": { "type": "string", "description": "Optional: Search by name, email, or phone" }
    }
  }
}
3.2 sales_create_orderCreates a master Sales Order and its associated line items in one transaction.{
  "name": "sales_create_order",
  "description": "Create a new sales order along with its line items.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "customer_id": { "type": "integer" },
      "order_date": { "type": "string", "format": "date-time" },
      "status": { "type": "string", "enum": ["PENDING", "PROCESSING", "SHIPPED", "CANCELLED"] },
      "items": {
        "type": "array",
        "description": "Array of SalesOrderDetails",
        "items": {
          "type": "object",
          "properties": {
            "product_id": { "type": "integer" },
            "quantity": { "type": "integer", "minimum": 1 },
            "unit_price": { "type": "number" }
          },
          "required": ["product_id", "quantity", "unit_price"]
        }
      }
    },
    "required": ["customer_id", "order_date", "items"]
  }
}
3.3 sales_list_invoicesRetrieves generated invoices.{
  "name": "sales_list_invoices",
  "description": "Retrieve invoices with pagination and status filters.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "page": { "type": "integer", "default": 1 },
      "limit": { "type": "integer", "default": 20 },
      "status": { "type": "string", "enum": ["UNPAID", "PAID", "OVERDUE", "VOID"], "description": "Filter by invoice status" },
      "customer_id": { "type": "integer", "description": "Filter invoices by customer" }
    }
  }
}
4. Purchasing & Supply Chain DomainAPIs for interacting with Suppliers and Purchase Orders.4.1 procurement_list_suppliersRetrieves supplier details.{
  "name": "procurement_list_suppliers",
  "description": "Retrieve a paginated list of suppliers/vendors.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "page": { "type": "integer", "default": 1 },
      "limit": { "type": "integer", "default": 20 }
    }
  }
}
4.2 procurement_create_purchase_orderGenerates a PO for a supplier.{
  "name": "procurement_create_purchase_order",
  "description": "Create a new purchase order for a supplier with line items.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "supplier_id": { "type": "integer" },
      "status": { "type": "string", "enum": ["DRAFT", "ISSUED", "RECEIVED", "CANCELLED"] },
      "items": {
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "product_id": { "type": "integer" },
            "quantity": { "type": "integer", "minimum": 1 },
            "unit_price": { "type": "number" }
          },
          "required": ["product_id", "quantity", "unit_price"]
        }
      }
    },
    "required": ["supplier_id", "items"]
  }
}
5. System Administration & Auditing DomainAPIs for User roles, access, and system auditing.5.1 admin_list_usersRetrieves system users.{
  "name": "admin_list_users",
  "description": "Retrieve system users with pagination.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "page": { "type": "integer", "default": 1 },
      "limit": { "type": "integer", "default": 20 },
      "role": { "type": "string", "description": "Filter by system role (e.g., ADMIN, MANAGER, STAFF)" }
    }
  }
}
5.2 admin_get_audit_logsRetrieves security and action audit logs.{
  "name": "admin_get_audit_logs",
  "description": "Retrieve system audit logs for compliance and monitoring.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "page": { "type": "integer", "default": 1 },
      "limit": { "type": "integer", "default": 100 },
      "user_id": { "type": "integer", "description": "Filter logs by a specific user ID" },
      "start_date": { "type": "string", "format": "date-time", "description": "Fetch logs from this timestamp" },
      "end_date": { "type": "string", "format": "date-time", "description": "Fetch logs up to this timestamp" }
    }
  }
}

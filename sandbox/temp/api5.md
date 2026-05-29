Enterprise System Detail APIs (MCP Format)This document defines the application programming interfaces (APIs) for fetching specific, single-record details from the database. These endpoints allow retrieval via Primary Keys (IDs) or Unique/Alternate Keys (such as Email, Username, or Name).These tools are formatted according to the Model Context Protocol (MCP) standard. For endpoints accepting multiple parameters, the client should provide at least one identifier to fetch the record.1. Human Resources (HR) & Payroll Domain1.1 hr_get_employeeFetch detailed information for a single employee.{
  "name": "hr_get_employee",
  "description": "Retrieve details of a specific employee using their ID or Email address.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "employee_id": { "type": "integer", "description": "Primary Key: Unique ID of the employee" },
      "email": { "type": "string", "format": "email", "description": "Unique Key: Employee's email address" }
    }
  }
}
1.2 hr_get_projectFetch details of a specific project, including its budget and timeline.{
  "name": "hr_get_project",
  "description": "Retrieve project details using the Project ID or exact Project Name.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "project_id": { "type": "integer", "description": "Primary Key: Unique ID of the project" },
      "project_name": { "type": "string", "description": "Unique Key: Exact name of the project" }
    }
  }
}
2. Inventory & Product Management Domain2.1 inventory_get_productFetch comprehensive product details, useful for checking stock or pricing.{
  "name": "inventory_get_product",
  "description": "Retrieve specific product details using its ID, SKU, or exact Product Name.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "product_id": { "type": "integer", "description": "Primary Key: Unique ID of the product" },
      "sku": { "type": "string", "description": "Unique Key: Stock Keeping Unit code" },
      "product_name": { "type": "string", "description": "Unique Key: Exact name of the product" }
    }
  }
}
3. Sales & CRM Domain3.1 crm_get_customerFetch detailed information for a single customer.{
  "name": "crm_get_customer",
  "description": "Retrieve customer details using their Customer ID or Email address.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "customer_id": { "type": "integer", "description": "Primary Key: Unique ID of the customer" },
      "email": { "type": "string", "format": "email", "description": "Unique Key: Customer's email address" }
    }
  }
}
3.2 sales_get_order_detailsFetch a specific sales order and all its associated line items (SalesOrderDetails).{
  "name": "sales_get_order_details",
  "description": "Retrieve a specific sales order, including its status, totals, and nested line items.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "order_id": { "type": "integer", "description": "Primary Key: Unique ID of the Sales Order" }
    },
    "required": ["order_id"]
  }
}
3.3 crm_get_support_ticketFetch a specific support ticket to review issue descriptions and status.{
  "name": "crm_get_support_ticket",
  "description": "Retrieve details of a specific customer support ticket.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "ticket_id": { "type": "integer", "description": "Primary Key: Unique ID of the support ticket" }
    },
    "required": ["ticket_id"]
  }
}
4. Purchasing & Supply Chain Domain4.1 procurement_get_supplierFetch details for a single supplier vendor.{
  "name": "procurement_get_supplier",
  "description": "Retrieve supplier details using their Supplier ID, Company Name, or Contact Email.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "supplier_id": { "type": "integer", "description": "Primary Key: Unique ID of the supplier" },
      "supplier_name": { "type": "string", "description": "Unique Key: Name of the supplier company" },
      "contact_email": { "type": "string", "format": "email", "description": "Unique Key: Supplier contact email" }
    }
  }
}
4.2 procurement_get_purchase_order_detailsFetch a specific purchase order and its associated line items (PurchaseOrderDetails).{
  "name": "procurement_get_purchase_order_details",
  "description": "Retrieve a specific purchase order, including status, supplier info, and line items.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "purchase_order_id": { "type": "integer", "description": "Primary Key: Unique ID of the Purchase Order" }
    },
    "required": ["purchase_order_id"]
  }
}
5. System Administration & Auditing Domain5.1 admin_get_userFetch details of a system user, including their assigned role and permissions.{
  "name": "admin_get_user",
  "description": "Retrieve system user account details using their User ID, Username, or Email.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "user_id": { "type": "integer", "description": "Primary Key: Unique ID of the user" },
      "username": { "type": "string", "description": "Unique Key: System username" },
      "email": { "type": "string", "format": "email", "description": "Unique Key: User's registered email" }
    }
  }
}

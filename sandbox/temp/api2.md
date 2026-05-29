Customer Management APIs (MCP Format)This document defines the application programming interfaces (APIs) specifically focused on the Customers table and its direct relationships (SalesOrders, SupportTickets, Leads).These tools are formatted according to the Model Context Protocol (MCP) standard to allow seamless integration with AI agents and CRM frontends.1. Core Customer Operations1.1 crm_list_customersRetrieves a paginated list of customers from the database.{
  "name": "crm_list_customers",
  "description": "Retrieve a paginated list of customers. Supports optional search by name, email, or phone.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "page": { "type": "integer", "default": 1, "minimum": 1 },
      "limit": { "type": "integer", "default": 20, "maximum": 100 },
      "search_query": { "type": "string", "description": "Search term to match against CustomerName, Email, or Phone" }
    }
  }
}
1.2 crm_get_customerRetrieves the complete profile of a single customer.{
  "name": "crm_get_customer",
  "description": "Retrieve detailed information for a specific customer using their unique ID.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "customer_id": { "type": "integer", "description": "Primary Key: Unique ID of the customer" }
    },
    "required": ["customer_id"]
  }
}
1.3 crm_create_customerAdds a new customer record to the database.{
  "name": "crm_create_customer",
  "description": "Create a new customer profile in the CRM.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "customer_name": { "type": "string", "maxLength": 100, "description": "Full name or company name of the customer" },
      "email": { "type": "string", "maxLength": 100, "format": "email" },
      "phone": { "type": "string", "maxLength": 20 },
      "address": { "type": "string", "description": "Physical or billing address" }
    },
    "required": ["customer_name"]
  }
}
1.4 crm_update_customerUpdates an existing customer's contact information or address.{
  "name": "crm_update_customer",
  "description": "Update specific fields of an existing customer record.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "customer_id": { "type": "integer", "description": "ID of the customer to update" },
      "customer_name": { "type": "string", "maxLength": 100 },
      "email": { "type": "string", "maxLength": 100, "format": "email" },
      "phone": { "type": "string", "maxLength": 20 },
      "address": { "type": "string" }
    },
    "required": ["customer_id"]
  }
}
2. Customer Relations (Customer 360 View)These endpoints utilize the foreign key relationships tied to CustomerID to fetch related transactional and support data.2.1 crm_get_customer_ordersFetches the sales history for a specific customer.{
  "name": "crm_get_customer_orders",
  "description": "Retrieve all Sales Orders associated with a specific customer.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "customer_id": { "type": "integer", "description": "ID of the customer" },
      "page": { "type": "integer", "default": 1 },
      "limit": { "type": "integer", "default": 20 },
      "status": { "type": "string", "description": "Optional: Filter orders by status (e.g., PENDING, SHIPPED)" }
    },
    "required": ["customer_id"]
  }
}
2.2 crm_get_customer_ticketsFetches the support history for a specific customer.{
  "name": "crm_get_customer_tickets",
  "description": "Retrieve all Support Tickets submitted by or associated with a specific customer.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "customer_id": { "type": "integer", "description": "ID of the customer" },
      "page": { "type": "integer", "default": 1 },
      "limit": { "type": "integer", "default": 20 },
      "status": { "type": "string", "description": "Optional: Filter tickets by status (e.g., OPEN, CLOSED)" }
    },
    "required": ["customer_id"]
  }
}
2.3 crm_get_customer_leadsFetches sales leads tied to an existing customer account (e.g., for cross-selling opportunities).{
  "name": "crm_get_customer_leads",
  "description": "Retrieve all sales Leads linked to a specific customer.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "customer_id": { "type": "integer", "description": "ID of the customer" },
      "status": { "type": "string", "description": "Optional: Filter leads by status" }
    },
    "required": ["customer_id"]
  }
}

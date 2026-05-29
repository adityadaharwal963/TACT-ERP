Order Management APIs (MCP Format)This document defines the application programming interfaces (APIs) focused on the lifecycle of orders within the system. It is divided into Sales Orders (outbound/revenue) and Purchase Orders (inbound/procurement), along with related billing and payment tables.These tools are formatted according to the Model Context Protocol (MCP) standard.1. Sales Orders (Outbound)APIs interacting with SalesOrders and SalesOrderDetails.1.1 sales_list_ordersRetrieves a paginated list of sales orders.{
  "name": "sales_list_orders",
  "description": "Retrieve a paginated list of sales orders, filterable by customer, status, or date range.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "page": { "type": "integer", "default": 1 },
      "limit": { "type": "integer", "default": 20 },
      "customer_id": { "type": "integer", "description": "Optional: Filter by specific customer" },
      "status": { "type": "string", "description": "Optional: Filter by order status (e.g., PENDING, SHIPPED, DELIVERED)" },
      "start_date": { "type": "string", "format": "date", "description": "Optional: Filter orders from this date" },
      "end_date": { "type": "string", "format": "date", "description": "Optional: Filter orders up to this date" }
    }
  }
}
1.2 sales_get_orderRetrieves a specific sales order along with its line items.{
  "name": "sales_get_order",
  "description": "Retrieve full details of a specific sales order, including its nested line items (SalesOrderDetails).",
  "inputSchema": {
    "type": "object",
    "properties": {
      "order_id": { "type": "integer", "description": "Primary Key: Unique ID of the Sales Order" }
    },
    "required": ["order_id"]
  }
}
1.3 sales_create_orderCreates a master Sales Order and its associated line items.{
  "name": "sales_create_order",
  "description": "Create a new sales order and its line items in a single transaction.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "customer_id": { "type": "integer", "description": "ID of the customer placing the order" },
      "order_date": { "type": "string", "format": "date-time" },
      "status": { "type": "string", "default": "PENDING" },
      "items": {
        "type": "array",
        "description": "List of products in the order",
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
    "required": ["customer_id", "items"]
  }
}
1.4 sales_update_order_statusUpdates the operational status of a sales order.{
  "name": "sales_update_order_status",
  "description": "Update the status of an existing sales order.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "order_id": { "type": "integer", "description": "ID of the order to update" },
      "status": { "type": "string", "description": "New status for the order" }
    },
    "required": ["order_id", "status"]
  }
}
2. Purchase Orders (Inbound / Procurement)APIs interacting with PurchaseOrders and PurchaseOrderDetails.2.1 procurement_list_purchase_ordersRetrieves a paginated list of purchase orders.{
  "name": "procurement_list_purchase_orders",
  "description": "Retrieve a paginated list of purchase orders issued to suppliers.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "page": { "type": "integer", "default": 1 },
      "limit": { "type": "integer", "default": 20 },
      "supplier_id": { "type": "integer", "description": "Optional: Filter by specific supplier" },
      "status": { "type": "string", "description": "Optional: Filter by PO status (e.g., DRAFT, ISSUED, RECEIVED)" }
    }
  }
}
2.2 procurement_get_purchase_orderRetrieves a specific purchase order along with its line items.{
  "name": "procurement_get_purchase_order",
  "description": "Retrieve full details of a specific purchase order, including its nested line items.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "purchase_order_id": { "type": "integer", "description": "Primary Key: Unique ID of the Purchase Order" }
    },
    "required": ["purchase_order_id"]
  }
}
2.3 procurement_create_purchase_orderCreates a master Purchase Order and its associated line items.{
  "name": "procurement_create_purchase_order",
  "description": "Create a new purchase order to restock inventory from a supplier.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "supplier_id": { "type": "integer", "description": "ID of the supplier" },
      "status": { "type": "string", "default": "DRAFT" },
      "items": {
        "type": "array",
        "description": "List of products being ordered",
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
3. Billing & PaymentsAPIs interacting with Invoices and Payments directly linked to Sales Orders.3.1 sales_generate_invoiceGenerates a new invoice based on an existing Sales Order.{
  "name": "sales_generate_invoice",
  "description": "Generate a new invoice tied to a specific Sales Order.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "order_id": { "type": "integer", "description": "ID of the Sales Order being invoiced" },
      "due_date": { "type": "string", "format": "date", "description": "Date by which the invoice should be paid" },
      "total_amount": { "type": "number", "description": "Total amount to be billed" }
    },
    "required": ["order_id", "due_date", "total_amount"]
  }
}
3.2 sales_record_paymentRecords a payment transaction against an Invoice.{
  "name": "sales_record_payment",
  "description": "Record a customer payment made against a specific Invoice.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "invoice_id": { "type": "integer", "description": "ID of the Invoice being paid" },
      "amount": { "type": "number", "description": "Amount paid in this transaction" },
      "payment_method": { "type": "string", "description": "Method of payment (e.g., CREDIT_CARD, WIRE_TRANSFER, CASH)" },
      "payment_date": { "type": "string", "format": "date-time" }
    },
    "required": ["invoice_id", "amount", "payment_method"]
  }
}

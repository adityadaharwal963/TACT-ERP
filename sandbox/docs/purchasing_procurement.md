# Purchasing & Procurement (Supply Chain) APIs

This document defines the application programming interfaces (APIs) for this domain, formatted according to the Model Context Protocol (MCP) standard.

## 1. analytics_get_supplier_spend_report
```json
{
  "name": "analytics_get_supplier_spend_report",
  "description": "Generate a report showing total amount spent per supplier based on Purchase Orders.",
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
      "min_spend_threshold": {
        "type": "number",
        "description": "Optional: Only show suppliers where total spend exceeds this amount"
      },
      "limit": {
        "type": "integer",
        "description": "Number of top suppliers to return",
        "default": 20
      }
    },
    "required": [
      "start_date",
      "end_date"
    ]
  }
}
```

## 2. procurement_list_suppliers
```json
{
  "name": "procurement_list_suppliers",
  "description": "Retrieve a paginated list of suppliers/vendors.",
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
      }
    }
  }
}
```

## 3. procurement_create_purchase_order
```json
{
  "name": "procurement_create_purchase_order",
  "description": "Create a new purchase order to restock inventory from a supplier.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "supplier_id": {
        "type": "integer",
        "description": "ID of the supplier"
      },
      "status": {
        "type": "string",
        "default": "DRAFT"
      },
      "items": {
        "type": "array",
        "description": "List of products being ordered",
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
      "supplier_id",
      "items"
    ]
  }
}
```

## 4. procurement_list_purchase_orders
```json
{
  "name": "procurement_list_purchase_orders",
  "description": "Retrieve a paginated list of purchase orders issued to suppliers.",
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
      "supplier_id": {
        "type": "integer",
        "description": "Optional: Filter by specific supplier"
      },
      "status": {
        "type": "string",
        "description": "Optional: Filter by PO status (e.g., DRAFT, ISSUED, RECEIVED)"
      }
    }
  }
}
```

## 5. procurement_get_purchase_order
```json
{
  "name": "procurement_get_purchase_order",
  "description": "Retrieve full details of a specific purchase order, including its nested line items.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "purchase_order_id": {
        "type": "integer",
        "description": "Primary Key: Unique ID of the Purchase Order"
      }
    },
    "required": [
      "purchase_order_id"
    ]
  }
}
```

## 6. procurement_get_supplier
```json
{
  "name": "procurement_get_supplier",
  "description": "Retrieve supplier details using their Supplier ID, Company Name, or Contact Email.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "supplier_id": {
        "type": "integer",
        "description": "Primary Key: Unique ID of the supplier"
      },
      "supplier_name": {
        "type": "string",
        "description": "Unique Key: Name of the supplier company"
      },
      "contact_email": {
        "type": "string",
        "format": "email",
        "description": "Unique Key: Supplier contact email"
      }
    }
  }
}
```

## 7. procurement_get_purchase_order_details
```json
{
  "name": "procurement_get_purchase_order_details",
  "description": "Retrieve a specific purchase order, including status, supplier info, and line items.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "purchase_order_id": {
        "type": "integer",
        "description": "Primary Key: Unique ID of the Purchase Order"
      }
    },
    "required": [
      "purchase_order_id"
    ]
  }
}
```

## 8. procurement_get_purchase_orders_by_date
```json
{
  "name": "procurement_get_purchase_orders_by_date",
  "description": "Retrieve purchase orders generated between a start and end date.",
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
      "supplier_id": {
        "type": "integer",
        "description": "Optional: Filter by a specific supplier"
      },
      "status": {
        "type": "string",
        "description": "Optional: Filter by PO status"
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


# Inventory & Product Management APIs

This document defines the application programming interfaces (APIs) for this domain, formatted according to the Model Context Protocol (MCP) standard.

## 1. analytics_get_top_selling_products
```json
{
  "name": "analytics_get_top_selling_products",
  "description": "Retrieve a list of the top-selling products over a given time period.",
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
      "metric": {
        "type": "string",
        "enum": [
          "REVENUE",
          "QUANTITY_SOLD"
        ],
        "description": "The metric used to rank the products",
        "default": "REVENUE"
      },
      "limit": {
        "type": "integer",
        "description": "Number of top products to return",
        "default": 10
      }
    },
    "required": [
      "start_date",
      "end_date"
    ]
  }
}
```

## 2. analytics_get_inventory_valuation
```json
{
  "name": "analytics_get_inventory_valuation",
  "description": "Calculate the total financial value of current inventory (Quantity * Price).",
  "inputSchema": {
    "type": "object",
    "properties": {
      "category_id": {
        "type": "integer",
        "description": "Optional: Filter valuation by a specific product category"
      },
      "supplier_id": {
        "type": "integer",
        "description": "Optional: Filter valuation by a specific supplier's products"
      }
    }
  }
}
```

## 3. inventory_list_products
```json
{
  "name": "inventory_list_products",
  "description": "Retrieve a paginated catalog of products, filterable by category and supplier.",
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
      "category_id": {
        "type": "integer",
        "description": "Optional: Filter by product category ID"
      },
      "supplier_id": {
        "type": "integer",
        "description": "Optional: Filter by supplier ID"
      }
    }
  }
}
```

## 4. inventory_record_stock_movement
```json
{
  "name": "inventory_record_stock_movement",
  "description": "Record a change in inventory levels (IN/OUT) for a specific product.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "product_id": {
        "type": "integer",
        "description": "ID of the product"
      },
      "quantity_change": {
        "type": "integer",
        "description": "Amount to adjust. Use positive for IN, negative for OUT"
      },
      "movement_type": {
        "type": "string",
        "enum": [
          "IN",
          "OUT",
          "ADJUSTMENT",
          "RETURN"
        ],
        "description": "Classification of the movement"
      }
    },
    "required": [
      "product_id",
      "quantity_change",
      "movement_type"
    ]
  }
}
```

## 5. inventory_get_product
```json
{
  "name": "inventory_get_product",
  "description": "Retrieve specific product details using its ID, SKU, or exact Product Name.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "product_id": {
        "type": "integer",
        "description": "Primary Key: Unique ID of the product"
      },
      "sku": {
        "type": "string",
        "description": "Unique Key: Stock Keeping Unit code"
      },
      "product_name": {
        "type": "string",
        "description": "Unique Key: Exact name of the product"
      }
    }
  }
}
```

## 6. inventory_get_stock_movements_by_date
```json
{
  "name": "inventory_get_stock_movements_by_date",
  "description": "Retrieve stock movements (adjustments, receipts, shipments) within a specified date and time range.",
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
      "product_id": {
        "type": "integer",
        "description": "Optional: Filter movements for a specific product"
      },
      "movement_type": {
        "type": "string",
        "description": "Optional: Filter by IN, OUT, etc."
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


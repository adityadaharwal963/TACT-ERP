Enterprise System Analytics APIs (MCP Format)This document defines the application programming interfaces (APIs) for retrieving analytical data, aggregations, and summary reports. These endpoints are designed for dashboards, KPI tracking, and Business Intelligence (BI) integrations.These tools are formatted according to the Model Context Protocol (MCP) standard.1. Sales & Revenue Analytics1.1 analytics_get_revenue_summaryCalculates total sales revenue over a specified period, optionally grouped by time intervals.{
  "name": "analytics_get_revenue_summary",
  "description": "Generate a summary of sales revenue within a date range, grouped by time intervals (e.g., daily, monthly).",
  "inputSchema": {
    "type": "object",
    "properties": {
      "start_date": { "type": "string", "format": "date", "description": "Start date for the report (YYYY-MM-DD)" },
      "end_date": { "type": "string", "format": "date", "description": "End date for the report (YYYY-MM-DD)" },
      "group_by": { 
        "type": "string", 
        "enum": ["DAY", "WEEK", "MONTH", "QUARTER", "YEAR"],
        "description": "Time interval to group the revenue data by",
        "default": "MONTH"
      },
      "status_filter": { "type": "string", "description": "Optional: Only include orders with this status (e.g., COMPLETED)" }
    },
    "required": ["start_date", "end_date"]
  }
}
1.2 analytics_get_top_selling_productsIdentifies the best-performing products based on quantity sold or total revenue generated.{
  "name": "analytics_get_top_selling_products",
  "description": "Retrieve a list of the top-selling products over a given time period.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "start_date": { "type": "string", "format": "date" },
      "end_date": { "type": "string", "format": "date" },
      "metric": { 
        "type": "string", 
        "enum": ["REVENUE", "QUANTITY_SOLD"],
        "description": "The metric used to rank the products",
        "default": "REVENUE"
      },
      "limit": { "type": "integer", "description": "Number of top products to return", "default": 10 }
    },
    "required": ["start_date", "end_date"]
  }
}
2. Financial & HR Analytics2.1 analytics_get_budget_utilizationCompares allocated budgets against actual departmental expenses.{
  "name": "analytics_get_budget_utilization",
  "description": "Generate a report comparing department budgets against actual expenses for a given fiscal year.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "fiscal_year": { "type": "integer", "description": "The fiscal year to analyze (e.g., 2026)" },
      "department_id": { "type": "integer", "description": "Optional: Filter by a specific department ID" }
    },
    "required": ["fiscal_year"]
  }
}
2.2 analytics_get_payroll_trendsAnalyzes payroll expenditure over time.{
  "name": "analytics_get_payroll_trends",
  "description": "Retrieve aggregated payroll costs over a specified time period, optionally grouped by department.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "start_date": { "type": "string", "format": "date" },
      "end_date": { "type": "string", "format": "date" },
      "group_by_department": { "type": "boolean", "description": "If true, breaks down the payroll costs by department", "default": false }
    },
    "required": ["start_date", "end_date"]
  }
}
3. Inventory & Procurement Analytics3.1 analytics_get_inventory_valuationCalculates the current financial value of stock on hand.{
  "name": "analytics_get_inventory_valuation",
  "description": "Calculate the total financial value of current inventory (Quantity * Price).",
  "inputSchema": {
    "type": "object",
    "properties": {
      "category_id": { "type": "integer", "description": "Optional: Filter valuation by a specific product category" },
      "supplier_id": { "type": "integer", "description": "Optional: Filter valuation by a specific supplier's products" }
    }
  }
}
3.2 analytics_get_supplier_spend_reportAnalyzes expenditure distribution across different suppliers.{
  "name": "analytics_get_supplier_spend_report",
  "description": "Generate a report showing total amount spent per supplier based on Purchase Orders.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "start_date": { "type": "string", "format": "date" },
      "end_date": { "type": "string", "format": "date" },
      "min_spend_threshold": { "type": "number", "description": "Optional: Only show suppliers where total spend exceeds this amount" },
      "limit": { "type": "integer", "description": "Number of top suppliers to return", "default": 20 }
    },
    "required": ["start_date", "end_date"]
  }
}
4. CRM & Operations Analytics4.1 analytics_get_lead_conversion_metricsProvides a breakdown of lead statuses to track sales funnel health.{
  "name": "analytics_get_lead_conversion_metrics",
  "description": "Retrieve a summary count of sales leads grouped by their current status (e.g., NEW, CONTACTED, CONVERTED).",
  "inputSchema": {
    "type": "object",
    "properties": {
      "start_date": { "type": "string", "format": "date", "description": "Optional: Filter by when the lead was created" },
      "end_date": { "type": "string", "format": "date" }
    }
  }
}
4.2 analytics_get_support_ticket_summaryAnalyzes customer support workload and resolution status.{
  "name": "analytics_get_support_ticket_summary",
  "description": "Retrieve an aggregated summary of support tickets grouped by status (OPEN, CLOSED, PENDING).",
  "inputSchema": {
    "type": "object",
    "properties": {
      "start_date": { "type": "string", "format": "date" },
      "end_date": { "type": "string", "format": "date" },
      "customer_id": { "type": "integer", "description": "Optional: Filter metrics for a specific customer" }
    }
  }
}

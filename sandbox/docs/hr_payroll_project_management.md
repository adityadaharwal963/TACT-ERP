# Human Resources (HR), Payroll & Project Management APIs

This document defines the application programming interfaces (APIs) for this domain, formatted according to the Model Context Protocol (MCP) standard.

## 1. analytics_get_payroll_trends
```json
{
  "name": "analytics_get_payroll_trends",
  "description": "Retrieve aggregated payroll costs over a specified time period, optionally grouped by department.",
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
      "group_by_department": {
        "type": "boolean",
        "description": "If true, breaks down the payroll costs by department",
        "default": false
      }
    },
    "required": [
      "start_date",
      "end_date"
    ]
  }
}
```

## 2. hr_list_employees
```json
{
  "name": "hr_list_employees",
  "description": "Retrieve a paginated list of employees with optional department filtering.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "page": {
        "type": "integer",
        "description": "Page number for pagination",
        "default": 1,
        "minimum": 1
      },
      "limit": {
        "type": "integer",
        "description": "Number of records per page",
        "default": 20,
        "maximum": 100
      },
      "department": {
        "type": "string",
        "description": "Optional: Filter by department name"
      },
      "jobTitle": {
        "type": "string",
        "description": "Optional: Filter by job title"
      }
    }
  }
}
```

## 3. hr_get_employee_payroll
```json
{
  "name": "hr_get_employee_payroll",
  "description": "Retrieve the payroll history for a specific employee ID.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "employee_id": {
        "type": "integer",
        "description": "Unique identifier of the employee"
      },
      "page": {
        "type": "integer",
        "default": 1
      },
      "limit": {
        "type": "integer",
        "default": 12
      }
    },
    "required": [
      "employee_id"
    ]
  }
}
```

## 4. hr_submit_expense_report
```json
{
  "name": "hr_submit_expense_report",
  "description": "Create a new expense report for an employee.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "employee_id": {
        "type": "integer",
        "description": "ID of the employee submitting the report"
      },
      "report_date": {
        "type": "string",
        "format": "date",
        "description": "Date of the report (YYYY-MM-DD)"
      },
      "total_amount": {
        "type": "number",
        "description": "Total amount requested"
      }
    },
    "required": [
      "employee_id",
      "report_date",
      "total_amount"
    ]
  }
}
```

## 5. hr_get_employee
```json
{
  "name": "hr_get_employee",
  "description": "Retrieve details of a specific employee using their ID or Email address.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "employee_id": {
        "type": "integer",
        "description": "Primary Key: Unique ID of the employee"
      },
      "email": {
        "type": "string",
        "format": "email",
        "description": "Unique Key: Employee's email address"
      }
    }
  }
}
```

## 6. hr_get_project
```json
{
  "name": "hr_get_project",
  "description": "Retrieve project details using the Project ID or exact Project Name.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "project_id": {
        "type": "integer",
        "description": "Primary Key: Unique ID of the project"
      },
      "project_name": {
        "type": "string",
        "description": "Unique Key: Exact name of the project"
      }
    }
  }
}
```

## 7. hr_get_expenses_by_date
```json
{
  "name": "hr_get_expenses_by_date",
  "description": "Retrieve expenses logged between a specific start and end date.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "start_date": {
        "type": "string",
        "format": "date",
        "description": "Beginning of the date range (YYYY-MM-DD)"
      },
      "end_date": {
        "type": "string",
        "format": "date",
        "description": "End of the date range (YYYY-MM-DD)"
      },
      "expense_category": {
        "type": "string",
        "description": "Optional: Filter by a specific expense category"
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

## 8. hr_get_tasks_due_in_range
```json
{
  "name": "hr_get_tasks_due_in_range",
  "description": "Retrieve project tasks that are due within a specific date range.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "start_date": {
        "type": "string",
        "format": "date",
        "description": "Start of the due date range (YYYY-MM-DD)"
      },
      "end_date": {
        "type": "string",
        "format": "date",
        "description": "End of the due date range (YYYY-MM-DD)"
      },
      "project_id": {
        "type": "integer",
        "description": "Optional: Filter by specific project"
      },
      "status": {
        "type": "string",
        "description": "Optional: Filter by task status"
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


# System Administration & Security APIs

This document defines the application programming interfaces (APIs) for this domain, formatted according to the Model Context Protocol (MCP) standard.

## 1. admin_list_users
```json
{
  "name": "admin_list_users",
  "description": "Retrieve system users with pagination.",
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
      "role": {
        "type": "string",
        "description": "Filter by system role (e.g., ADMIN, MANAGER, STAFF)"
      }
    }
  }
}
```

## 2. admin_get_audit_logs
```json
{
  "name": "admin_get_audit_logs",
  "description": "Retrieve system audit logs for compliance and monitoring.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "page": {
        "type": "integer",
        "default": 1
      },
      "limit": {
        "type": "integer",
        "default": 100
      },
      "user_id": {
        "type": "integer",
        "description": "Filter logs by a specific user ID"
      },
      "start_date": {
        "type": "string",
        "format": "date-time",
        "description": "Fetch logs from this timestamp"
      },
      "end_date": {
        "type": "string",
        "format": "date-time",
        "description": "Fetch logs up to this timestamp"
      }
    }
  }
}
```

## 3. admin_get_user
```json
{
  "name": "admin_get_user",
  "description": "Retrieve system user account details using their User ID, Username, or Email.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "user_id": {
        "type": "integer",
        "description": "Primary Key: Unique ID of the user"
      },
      "username": {
        "type": "string",
        "description": "Unique Key: System username"
      },
      "email": {
        "type": "string",
        "format": "email",
        "description": "Unique Key: User's registered email"
      }
    }
  }
}
```

## 4. admin_get_audit_logs_by_date
```json
{
  "name": "admin_get_audit_logs_by_date",
  "description": "Retrieve system audit logs and user actions within a specified date/time range.",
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
      "user_id": {
        "type": "integer",
        "description": "Optional: Isolate logs to a specific user"
      },
      "page": {
        "type": "integer",
        "default": 1
      },
      "limit": {
        "type": "integer",
        "default": 200
      }
    },
    "required": [
      "start_date",
      "end_date"
    ]
  }
}
```


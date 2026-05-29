# **Database Schema Documentation**

This document outlines the database schema derived from the provided Entity-Relationship (ER) Diagram. It details all 29 tables, their columns, data types, keys, and relationships.

## **1\. Employees**

**Columns:**

| Column Name | Data Type | Constraints/Keys |
| :---- | :---- | :---- |
| EmployeeID | int | Primary Key (PK) |
| FirstName | varchar(50) |  |
| LastName | varchar(50) |  |
| Email | varchar(100) |  |
| Phone | varchar(20) |  |
| JobTitle | varchar(50) |  |
| Department | varchar(50) |  |
| HireDate | date |  |
| Salary | decimal(10,2) |  |

**Relationships:**

* **One-to-Many** with Payroll (EmployeeID references EmployeeID)  
* **One-to-Many** with Tasks (EmployeeID referenced by AssignedTo)  
* **One-to-Many** with expense\_reports (EmployeeID referenced by employee\_id)

## **2\. Projects**

**Columns:**

| Column Name | Data Type | Constraints/Keys |
| :---- | :---- | :---- |
| ProjectID | int | Primary Key (PK) |
| ProjectName | varchar(100) |  |
| StartDate | date |  |
| EndDate | date |  |
| Budget | decimal(12,2) |  |
| Status | enum | (projects\_status\_enum) |

**Relationships:**

* **One-to-Many** with Tasks (ProjectID references ProjectID)

## **3\. UserRoles**

**Columns:**

| Column Name | Data Type | Constraints/Keys |
| :---- | :---- | :---- |
| RoleID | int | Primary Key (PK) |
| RoleName | varchar(50) |  |

**Relationships:**

* **One-to-Many** with UserPermissions (RoleID references RoleID)

## **4\. UserPermissions**

**Columns:**

| Column Name | Data Type | Constraints/Keys |
| :---- | :---- | :---- |
| PermissionID | int | Primary Key (PK) |
| RoleID | int | Foreign Key (FK) |
| PermissionName | varchar(100) |  |

**Relationships:**

* **Many-to-One** with UserRoles (References RoleID)

## **5\. Payroll**

**Columns:**

| Column Name | Data Type | Constraints/Keys |
| :---- | :---- | :---- |
| PayrollID | int | Primary Key (PK) |
| EmployeeID | int | Foreign Key (FK) |
| Salary | decimal(10,2) |  |
| PayDate | date |  |

**Relationships:**

* **Many-to-One** with Employees (References EmployeeID)

## **6\. Tasks**

**Columns:**

| Column Name | Data Type | Constraints/Keys |
| :---- | :---- | :---- |
| TaskID | int | Primary Key (PK) |
| ProjectID | int | Foreign Key (FK) |
| AssignedTo | int | Foreign Key (FK) |
| TaskName | varchar(255) |  |
| StartDate | date |  |
| DueDate | date |  |
| Status | enum | (tasks\_status\_enum) |

**Relationships:**

* **Many-to-One** with Projects (References ProjectID)  
* **Many-to-One** with Employees (References EmployeeID via AssignedTo)

## **7\. Expenses (General)**

**Columns:**

| Column Name | Data Type | Constraints/Keys |
| :---- | :---- | :---- |
| ExpenseID | int | Primary Key (PK) |
| ExpenseCategory | varchar(50) |  |
| Amount | decimal(10,2) |  |
| ExpenseDate | date |  |
| Description | text |  |

**Relationships:**

* *No explicit visual relations shown in the diagram.*

## **8\. expense\_reports**

**Columns:**

| Column Name | Data Type | Constraints/Keys |
| :---- | :---- | :---- |
| expense\_report\_id | int | Primary Key (PK) |
| employee\_id | int | Foreign Key (FK) |
| report\_date | date |  |
| total\_amount | decimal(10,2) |  |

**Relationships:**

* **Many-to-One** with Employees (References EmployeeID)

## **9\. expenses (Departmental)**

**Columns:**

| Column Name | Data Type | Constraints/Keys |
| :---- | :---- | :---- |
| expense\_id | int | Primary Key (PK) |
| department\_id | int |  |
| expense\_date | date |  |
| amount | decimal(10,2) |  |
| description | varchar(255) |  |

**Relationships:**

* *Implicit relationship with a Department table (not shown in diagram).*

## **10\. invoices (Standard)**

**Columns:**

| Column Name | Data Type | Constraints/Keys |
| :---- | :---- | :---- |
| invoice\_id | int | Primary Key (PK) |
| order\_id | int |  |
| invoice\_date | date |  |
| due\_date | date |  |
| total\_amount | decimal(10,2) |  |

**Relationships:**

* **One-to-Many** with Invoice\_Items (invoice\_id referenced by invoice\_id)

## **11\. Invoice\_Items**

**Columns:**

| Column Name | Data Type | Constraints/Keys |
| :---- | :---- | :---- |
| invoice\_item\_id | int | Primary Key (PK) |
| invoice\_id | int | Foreign Key (FK) |
| product\_id | int | Foreign Key (FK) |
| quantity | int |  |
| price | decimal(10,2) |  |

**Relationships:**

* **Many-to-One** with invoices (References invoice\_id)  
* **Many-to-One** with Products (References ProductID)

## **12\. Leads**

**Columns:**

| Column Name | Data Type | Constraints/Keys |
| :---- | :---- | :---- |
| LeadID | int | Primary Key (PK) |
| CustomerID | int | Foreign Key (FK) |
| LeadSource | varchar(100) |  |
| Status | enum | (leads\_status\_enum) |
| Notes | text |  |

**Relationships:**

* **Many-to-One** with Customers (References CustomerID)

## **13\. vendor\_order\_details**

**Columns:**

| Column Name | Data Type | Constraints/Keys |
| :---- | :---- | :---- |
| vendor\_order\_detail\_id | int | Primary Key (PK) |
| vendor\_order\_id | int |  |
| product\_id | int | Foreign Key (FK) |
| quantity | int |  |
| price | decimal(10,2) |  |

**Relationships:**

* **Many-to-One** with Products (References ProductID)

## **14\. budgets**

**Columns:**

| Column Name | Data Type | Constraints/Keys |
| :---- | :---- | :---- |
| budget\_id | int | Primary Key (PK) |
| department\_id | int |  |
| fiscal\_year | int |  |
| amount | decimal(10,2) |  |

**Relationships:**

* *No explicit visual relations shown in the diagram.*

## **15\. SupportTickets**

**Columns:**

| Column Name | Data Type | Constraints/Keys |
| :---- | :---- | :---- |
| TicketID | int | Primary Key (PK) |
| CustomerID | int | Foreign Key (FK) |
| IssueDescription | text |  |
| Status | enum | (supporttickets\_status\_enum) |
| CreatedAt | timestamp |  |

**Relationships:**

* **Many-to-One** with Customers (References CustomerID)

## **16\. Users**

**Columns:**

| Column Name | Data Type | Constraints/Keys |
| :---- | :---- | :---- |
| UserID | int | Primary Key (PK) |
| Username | varchar(50) |  |
| PasswordHash | varchar(255) |  |
| Email | varchar(100) |  |
| Role | varchar(50) |  |
| CreatedAt | timestamp |  |

**Relationships:**

* **One-to-Many** with AuditLogs (UserID referenced by UserID)

## **17\. AuditLogs**

**Columns:**

| Column Name | Data Type | Constraints/Keys |
| :---- | :---- | :---- |
| LogID | int | Primary Key (PK) |
| UserID | int | Foreign Key (FK) |
| Action | varchar(255) |  |
| Timestamp | timestamp |  |

**Relationships:**

* **Many-to-One** with Users (References UserID)

## **18\. Customers**

**Columns:**

| Column Name | Data Type | Constraints/Keys |
| :---- | :---- | :---- |
| CustomerID | int | Primary Key (PK) |
| CustomerName | varchar(100) |  |
| Email | varchar(100) |  |
| Phone | varchar(20) |  |
| Address | text |  |

**Relationships:**

* **One-to-Many** with SupportTickets (CustomerID references CustomerID)  
* **One-to-Many** with Leads (CustomerID references CustomerID)  
* **One-to-Many** with SalesOrders (CustomerID references CustomerID)

## **19\. SystemReports**

**Columns:**

| Column Name | Data Type | Constraints/Keys |
| :---- | :---- | :---- |
| ReportID | int | Primary Key (PK) |
| ReportName | varchar(100) |  |
| CreatedAt | timestamp |  |

**Relationships:**

* *No explicit visual relations shown in the diagram.*

## **20\. SalesOrders**

**Columns:**

| Column Name | Data Type | Constraints/Keys |
| :---- | :---- | :---- |
| OrderID | int | Primary Key (PK) |
| CustomerID | int | Foreign Key (FK) |
| OrderDate | timestamp |  |
| TotalAmount | decimal(10,2) |  |
| Status | enum | (salesorders\_status\_enum) |

**Relationships:**

* **Many-to-One** with Customers (References CustomerID)  
* **One-to-Many** with SalesOrderDetails (OrderID referenced by OrderID)  
* **One-to-One / One-to-Many** with Invoices (Main) (OrderID referenced by OrderID)

## **21\. SalesOrderDetails**

**Columns:**

| Column Name | Data Type | Constraints/Keys |
| :---- | :---- | :---- |
| OrderDetailID | int | Primary Key (PK) |
| OrderID | int | Foreign Key (FK) |
| ProductID | int | Foreign Key (FK) |
| Quantity | int |  |
| UnitPrice | decimal(10,2) |  |
| Total | decimal(10,2) |  |

**Relationships:**

* **Many-to-One** with SalesOrders (References OrderID)  
* **Many-to-One** with Products (References ProductID)

## **22\. Invoices (Main)**

**Columns:**

| Column Name | Data Type | Constraints/Keys |
| :---- | :---- | :---- |
| InvoiceID | int | Primary Key (PK) |
| OrderID | int | Foreign Key (FK) |
| InvoiceDate | timestamp |  |
| TotalAmount | decimal(10,2) |  |
| PaidAmount | decimal(10,2) |  |
| DueDate | date |  |
| Status | enum | (invoices\_status\_enum) |

**Relationships:**

* **Many-to-One** with SalesOrders (References OrderID)  
* **One-to-Many** with Payments (InvoiceID referenced by InvoiceID)

## **23\. Payments**

**Columns:**

| Column Name | Data Type | Constraints/Keys |
| :---- | :---- | :---- |
| PaymentID | int | Primary Key (PK) |
| InvoiceID | int | Foreign Key (FK) |
| PaymentDate | timestamp |  |
| Amount | decimal(10,2) |  |
| PaymentMethod | enum | (payments\_paymentmethod\_enum) |

**Relationships:**

* **Many-to-One** with Invoices (Main) (References InvoiceID)

## **24\. PurchaseOrders**

**Columns:**

| Column Name | Data Type | Constraints/Keys |
| :---- | :---- | :---- |
| PurchaseOrderID | int | Primary Key (PK) |
| SupplierID | int | Foreign Key (FK) |
| OrderDate | timestamp |  |
| Status | enum | (purchaseorders\_status\_enum) |

**Relationships:**

* **Many-to-One** with Suppliers (References SupplierID)  
* **One-to-Many** with PurchaseOrderDetails (PurchaseOrderID referenced by PurchaseOrderID)

## **25\. PurchaseOrderDetails**

**Columns:**

| Column Name | Data Type | Constraints/Keys |
| :---- | :---- | :---- |
| PurchaseDetailID | int | Primary Key (PK) |
| PurchaseOrderID | int | Foreign Key (FK) |
| ProductID | int | Foreign Key (FK) |
| Quantity | int |  |
| UnitPrice | decimal(10,2) |  |
| Total | decimal(10,2) |  |

**Relationships:**

* **Many-to-One** with PurchaseOrders (References PurchaseOrderID)  
* **Many-to-One** with Products (References ProductID)

## **26\. Products**

**Columns:**

| Column Name | Data Type | Constraints/Keys |
| :---- | :---- | :---- |
| ProductID | int | Primary Key (PK) |
| ProductName | varchar(100) |  |
| SKU | varchar(50) |  |
| CategoryID | int | Foreign Key (FK) |
| SupplierID | int | Foreign Key (FK) |
| Quantity | int |  |
| Price | decimal(10,2) |  |

**Relationships:**

* **Many-to-One** with ProductCategories (References CategoryID)  
* **Many-to-One** with Suppliers (References SupplierID)  
* **One-to-Many** with SalesOrderDetails (ProductID referenced by ProductID)  
* **One-to-Many** with PurchaseOrderDetails (ProductID referenced by ProductID)  
* **One-to-Many** with StockMovements (ProductID referenced by ProductID)  
* **One-to-Many** with Invoice\_Items (ProductID referenced by product\_id)  
* **One-to-Many** with vendor\_order\_details (ProductID referenced by product\_id)

## **27\. ProductCategories**

**Columns:**

| Column Name | Data Type | Constraints/Keys |
| :---- | :---- | :---- |
| CategoryID | int | Primary Key (PK) |
| CategoryName | varchar(100) |  |

**Relationships:**

* **One-to-Many** with Products (CategoryID referenced by CategoryID)

## **28\. Suppliers**

**Columns:**

| Column Name | Data Type | Constraints/Keys |
| :---- | :---- | :---- |
| SupplierID | int | Primary Key (PK) |
| SupplierName | varchar(100) |  |
| ContactName | varchar(100) |  |
| ContactEmail | varchar(100) |  |
| Phone | varchar(20) |  |

**Relationships:**

* **One-to-Many** with Products (SupplierID referenced by SupplierID)  
* **One-to-Many** with PurchaseOrders (SupplierID referenced by SupplierID)

## **29\. StockMovements**

**Columns:**

| Column Name | Data Type | Constraints/Keys |
| :---- | :---- | :---- |
| MovementID | int | Primary Key (PK) |
| ProductID | int | Foreign Key (FK) |
| QuantityChange | int |  |
| MovementType | enum | (stockmovements\_movementtype\_enum) |
| MovementDate | timestamp |  |

**Relationships:**

* **Many-to-One** with Products (References ProductID)
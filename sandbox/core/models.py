from django.db import models

class ProjectStatus(models.TextChoices):
    PLANNED = 'PLANNED', 'Planned'
    IN_PROGRESS = 'IN_PROGRESS', 'In Progress'
    COMPLETED = 'COMPLETED', 'Completed'
    ON_HOLD = 'ON_HOLD', 'On Hold'
    CANCELLED = 'CANCELLED', 'Cancelled'

class TaskStatus(models.TextChoices):
    PENDING = 'PENDING', 'Pending'
    IN_PROGRESS = 'IN_PROGRESS', 'In Progress'
    COMPLETED = 'COMPLETED', 'Completed'

class LeadStatus(models.TextChoices):
    NEW = 'NEW', 'New'
    CONTACTED = 'CONTACTED', 'Contacted'
    QUALIFIED = 'QUALIFIED', 'Qualified'
    LOST = 'LOST', 'Lost'
    PROPOSAL = 'PROPOSAL','Proposal'
    NEGOTIATION = 'NEGOTIATION','Negotiation'
    

class SupportTicketStatus(models.TextChoices):
    OPEN = 'OPEN', 'Open'
    IN_PROGRESS = 'IN_PROGRESS', 'In Progress'
    RESOLVED = 'RESOLVED', 'Resolved'
    CLOSED = 'CLOSED', 'Closed'

class SalesOrderStatus(models.TextChoices):
    PENDING = 'PENDING', 'Pending'
    PROCESSING = 'PROCESSING', 'Processing'
    SHIPPED = 'SHIPPED', 'Shipped'
    DELIVERED = 'DELIVERED', 'Delivered'
    CANCELLED = 'CANCELLED', 'Cancelled'

class InvoiceStatus(models.TextChoices):
    UNPAID = 'UNPAID', 'Unpaid'
    PARTIALLY_PAID = 'PARTIALLY_PAID', 'Partially Paid'
    PAID = 'PAID', 'Paid'
    OVERDUE = 'OVERDUE', 'Overdue'

class PaymentMethod(models.TextChoices):
    CREDIT_CARD = 'CREDIT_CARD', 'Credit Card'
    BANK_TRANSFER = 'BANK_TRANSFER', 'Bank Transfer'
    CASH = 'CASH', 'Cash'
    PAYPAL = 'PAYPAL', 'PayPal'

class PurchaseOrderStatus(models.TextChoices):
    DRAFT = 'DRAFT', 'Draft'
    SUBMITTED = 'SUBMITTED', 'Submitted'
    APPROVED = 'APPROVED', 'Approved'
    RECEIVED = 'RECEIVED', 'Received'
    CANCELLED = 'CANCELLED', 'Cancelled'

class StockMovementType(models.TextChoices):
    IN = 'IN', 'In'
    OUT = 'OUT', 'Out'
    ADJUSTMENT = 'ADJUSTMENT', 'Adjustment'


class Employee(models.Model):
    EmployeeID = models.AutoField(primary_key=True)
    FirstName = models.CharField(max_length=50)
    LastName = models.CharField(max_length=50)
    Email = models.CharField(max_length=100)
    Phone = models.CharField(max_length=20)
    JobTitle = models.CharField(max_length=50)
    Department = models.CharField(max_length=50)
    HireDate = models.DateField()
    Salary = models.DecimalField(max_digits=10, decimal_places=2)


class Project(models.Model):
    ProjectID = models.AutoField(primary_key=True)
    ProjectName = models.CharField(max_length=100)
    StartDate = models.DateField()
    EndDate = models.DateField()
    Budget = models.DecimalField(max_digits=12, decimal_places=2)
    Status = models.CharField(max_length=20, choices=ProjectStatus.choices)


class UserRole(models.Model):
    RoleID = models.AutoField(primary_key=True)
    RoleName = models.CharField(max_length=50)


class UserPermission(models.Model):
    PermissionID = models.AutoField(primary_key=True)
    RoleID = models.ForeignKey('UserRole', on_delete=models.CASCADE, db_column='RoleID')
    PermissionName = models.CharField(max_length=100)


class Payroll(models.Model):
    PayrollID = models.AutoField(primary_key=True)
    EmployeeID = models.ForeignKey('Employee', on_delete=models.CASCADE, db_column='EmployeeID')
    Salary = models.DecimalField(max_digits=10, decimal_places=2)
    PayDate = models.DateField()


class Task(models.Model):
    TaskID = models.AutoField(primary_key=True)
    ProjectID = models.ForeignKey('Project', on_delete=models.CASCADE, db_column='ProjectID')
    AssignedTo = models.ForeignKey('Employee', on_delete=models.SET_NULL, null=True, db_column='AssignedTo')
    TaskName = models.CharField(max_length=255)
    StartDate = models.DateField()
    DueDate = models.DateField()
    Status = models.CharField(max_length=20, choices=TaskStatus.choices)


class Expense(models.Model):
    ExpenseID = models.AutoField(primary_key=True)
    ExpenseCategory = models.CharField(max_length=50)
    Amount = models.DecimalField(max_digits=10, decimal_places=2)
    ExpenseDate = models.DateField()
    Description = models.TextField()


class ExpenseReport(models.Model):
    expense_report_id = models.AutoField(primary_key=True)
    employee_id = models.ForeignKey('Employee', on_delete=models.CASCADE, db_column='employee_id')
    report_date = models.DateField()
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)


class DepartmentExpense(models.Model):
    expense_id = models.AutoField(primary_key=True)
    department_id = models.IntegerField()
    expense_date = models.DateField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.CharField(max_length=255)


class InvoiceStandard(models.Model):
    invoice_id = models.AutoField(primary_key=True)
    order_id = models.IntegerField()
    invoice_date = models.DateField()
    due_date = models.DateField()
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)


class InvoiceItem(models.Model):
    invoice_item_id = models.AutoField(primary_key=True)
    invoice_id = models.ForeignKey('InvoiceStandard', on_delete=models.CASCADE, db_column='invoice_id')
    product_id = models.ForeignKey('Product', on_delete=models.CASCADE, db_column='product_id')
    quantity = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)


class Customer(models.Model):
    CustomerID = models.AutoField(primary_key=True)
    CustomerName = models.CharField(max_length=100)
    Email = models.CharField(max_length=100)
    Phone = models.CharField(max_length=20)
    Address = models.TextField()


class Lead(models.Model):
    LeadID = models.AutoField(primary_key=True)
    CustomerID = models.ForeignKey('Customer', on_delete=models.CASCADE, db_column='CustomerID')
    LeadSource = models.CharField(max_length=100)
    Status = models.CharField(max_length=20, choices=LeadStatus.choices)
    Notes = models.TextField()


class VendorOrderDetail(models.Model):
    vendor_order_detail_id = models.AutoField(primary_key=True)
    vendor_order_id = models.IntegerField()
    product_id = models.ForeignKey('Product', on_delete=models.CASCADE, db_column='product_id')
    quantity = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)


class Budget(models.Model):
    budget_id = models.AutoField(primary_key=True)
    department_id = models.IntegerField()
    fiscal_year = models.IntegerField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)


class SupportTicket(models.Model):
    TicketID = models.AutoField(primary_key=True)
    CustomerID = models.ForeignKey('Customer', on_delete=models.CASCADE, db_column='CustomerID')
    IssueDescription = models.TextField()
    Status = models.CharField(max_length=20, choices=SupportTicketStatus.choices)
    CreatedAt = models.DateTimeField(auto_now_add=True)


class User(models.Model):
    UserID = models.AutoField(primary_key=True)
    Username = models.CharField(max_length=50)
    PasswordHash = models.CharField(max_length=255)
    Email = models.CharField(max_length=100)
    Role = models.CharField(max_length=50)
    CreatedAt = models.DateTimeField(auto_now_add=True)


class AuditLog(models.Model):
    LogID = models.AutoField(primary_key=True)
    UserID = models.ForeignKey('User', on_delete=models.CASCADE, db_column='UserID')
    Action = models.CharField(max_length=255)
    Timestamp = models.DateTimeField(auto_now_add=True)


class SystemReport(models.Model):
    ReportID = models.AutoField(primary_key=True)
    ReportName = models.CharField(max_length=100)
    CreatedAt = models.DateTimeField(auto_now_add=True)


class SalesOrder(models.Model):
    OrderID = models.AutoField(primary_key=True)
    CustomerID = models.ForeignKey('Customer', on_delete=models.CASCADE, db_column='CustomerID')
    OrderDate = models.DateTimeField()
    TotalAmount = models.DecimalField(max_digits=10, decimal_places=2)
    Status = models.CharField(max_length=20, choices=SalesOrderStatus.choices)


class SalesOrderDetail(models.Model):
    OrderDetailID = models.AutoField(primary_key=True)
    OrderID = models.ForeignKey('SalesOrder', on_delete=models.CASCADE, db_column='OrderID')
    ProductID = models.ForeignKey('Product', on_delete=models.CASCADE, db_column='ProductID')
    Quantity = models.IntegerField()
    UnitPrice = models.DecimalField(max_digits=10, decimal_places=2)
    Total = models.DecimalField(max_digits=10, decimal_places=2)


class InvoiceMain(models.Model):
    InvoiceID = models.AutoField(primary_key=True)
    OrderID = models.ForeignKey('SalesOrder', on_delete=models.CASCADE, db_column='OrderID')
    InvoiceDate = models.DateTimeField()
    TotalAmount = models.DecimalField(max_digits=10, decimal_places=2)
    PaidAmount = models.DecimalField(max_digits=10, decimal_places=2)
    DueDate = models.DateField()
    Status = models.CharField(max_length=20, choices=InvoiceStatus.choices)


class Payment(models.Model):
    PaymentID = models.AutoField(primary_key=True)
    InvoiceID = models.ForeignKey('InvoiceMain', on_delete=models.CASCADE, db_column='InvoiceID')
    PaymentDate = models.DateTimeField()
    Amount = models.DecimalField(max_digits=10, decimal_places=2)
    PaymentMethod = models.CharField(max_length=20, choices=PaymentMethod.choices)


class PurchaseOrder(models.Model):
    PurchaseOrderID = models.AutoField(primary_key=True)
    SupplierID = models.ForeignKey('Supplier', on_delete=models.CASCADE, db_column='SupplierID')
    OrderDate = models.DateTimeField()
    Status = models.CharField(max_length=20, choices=PurchaseOrderStatus.choices)


class PurchaseOrderDetail(models.Model):
    PurchaseDetailID = models.AutoField(primary_key=True)
    PurchaseOrderID = models.ForeignKey('PurchaseOrder', on_delete=models.CASCADE, db_column='PurchaseOrderID')
    ProductID = models.ForeignKey('Product', on_delete=models.CASCADE, db_column='ProductID')
    Quantity = models.IntegerField()
    UnitPrice = models.DecimalField(max_digits=10, decimal_places=2)
    Total = models.DecimalField(max_digits=10, decimal_places=2)


class ProductCategory(models.Model):
    CategoryID = models.AutoField(primary_key=True)
    CategoryName = models.CharField(max_length=100)


class Supplier(models.Model):
    SupplierID = models.AutoField(primary_key=True)
    SupplierName = models.CharField(max_length=100)
    ContactName = models.CharField(max_length=100)
    ContactEmail = models.CharField(max_length=100)
    Phone = models.CharField(max_length=20)


class Product(models.Model):
    ProductID = models.AutoField(primary_key=True)
    ProductName = models.CharField(max_length=100)
    SKU = models.CharField(max_length=50)
    CategoryID = models.ForeignKey('ProductCategory', on_delete=models.CASCADE, db_column='CategoryID')
    SupplierID = models.ForeignKey('Supplier', on_delete=models.CASCADE, db_column='SupplierID')
    Quantity = models.IntegerField()
    Price = models.DecimalField(max_digits=10, decimal_places=2)


class StockMovement(models.Model):
    MovementID = models.AutoField(primary_key=True)
    ProductID = models.ForeignKey('Product', on_delete=models.CASCADE, db_column='ProductID')
    QuantityChange = models.IntegerField()
    MovementType = models.CharField(max_length=20, choices=StockMovementType.choices)
    MovementDate = models.DateTimeField()

from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import date, datetime
from decimal import Decimal
from core.models import (
    Employee, Project, UserRole, UserPermission, Payroll, Task,
    Expense, ExpenseReport, DepartmentExpense, InvoiceStandard, InvoiceItem,
    Customer, Lead, VendorOrderDetail, Budget, SupportTicket, User,
    AuditLog, SystemReport, SalesOrder, SalesOrderDetail, InvoiceMain,
    Payment, PurchaseOrder, PurchaseOrderDetail, ProductCategory, Supplier,
    Product, StockMovement, ProjectStatus, TaskStatus, LeadStatus,
    SupportTicketStatus, SalesOrderStatus, InvoiceStatus, PaymentMethod,
    PurchaseOrderStatus, StockMovementType
)

class Command(BaseCommand):
    help = 'Seed the database with explicit manufacturing data aligning with exact models'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Starting explicit manufacturing database seeding...'))

        self.seed_user_roles()
        self.seed_user_permissions()
        self.seed_users()
        self.seed_employees()
        self.seed_projects()
        self.seed_tasks()
        self.seed_payroll()
        self.seed_product_categories()
        self.seed_suppliers()
        self.seed_products()
        self.seed_stock_movements()
        self.seed_customers()
        self.seed_leads()
        self.seed_sales_orders()
        self.seed_sales_order_details()
        self.seed_purchase_orders()
        self.seed_purchase_order_details()
        self.seed_support_tickets()
        self.seed_budgets()
        self.seed_expenses()
        self.seed_expense_reports()
        self.seed_department_expenses()
        self.seed_invoice_standards_and_items()
        self.seed_vendor_order_details()
        self.seed_invoices_main_and_payments()
        self.seed_system_reports()
        self.seed_audit_logs()

        self.stdout.write(self.style.SUCCESS('Seeding completed successfully!'))

    def seed_user_roles(self):
        self.stdout.write('Seeding User Roles...')
        roles = [
            'Admin', 'Production Manager', 'Floor Supervisor', 
            'Quality Control', 'Inventory Clerk', 'Sales Representative', 
            'Maintenance Engineer', 'HR Manager', 'Finance Director', 
            'IT Support', 'Logistics Coordinator', 'Customer Service Rep'
        ]
        for role_name in roles:
            UserRole.objects.get_or_create(RoleName=role_name)

    def seed_user_permissions(self):
        self.stdout.write('Seeding User Permissions (15 entries)...')
        admin_role = UserRole.objects.get(RoleName='Admin')
        prod_role = UserRole.objects.get(RoleName='Production Manager')
        sales_role = UserRole.objects.get(RoleName='Sales Representative')
        hr_role = UserRole.objects.get(RoleName='HR Manager')
        finance_role = UserRole.objects.get(RoleName='Finance Director')

        perms_data = [
            (admin_role, 'VIEW_ALL_DATA'),
            (admin_role, 'EDIT_ALL_DATA'),
            (admin_role, 'DELETE_ALL_DATA'),
            (admin_role, 'MANAGE_USERS'),
            (prod_role, 'VIEW_PROJECTS'),
            (prod_role, 'EDIT_PROJECTS'),
            (prod_role, 'APPROVE_TASKS'),
            (sales_role, 'VIEW_CUSTOMERS'),
            (sales_role, 'CREATE_LEADS'),
            (sales_role, 'CREATE_SALES_ORDERS'),
            (hr_role, 'VIEW_EMPLOYEES'),
            (hr_role, 'MANAGE_PAYROLL'),
            (finance_role, 'VIEW_BUDGETS'),
            (finance_role, 'EDIT_INVOICES'),
            (finance_role, 'MANAGE_PAYMENTS')
        ]
        
        for role, perm_name in perms_data:
            UserPermission.objects.get_or_create(RoleID=role, PermissionName=perm_name)

        # Maintenance Engineer (Role ID 7) — seed for permission_revocation_and_role_downgrade
        maint_role = UserRole.objects.get(RoleName='Maintenance Engineer')
        maint_perms = [
            'VIEW_EQUIPMENT_LOGS',
            'EDIT_MAINTENANCE_RECORDS',
            'APPROVE_WORK_ORDERS',        # elevated — this is what gets revoked
        ]
        for perm_name in maint_perms:
            UserPermission.objects.get_or_create(RoleID=maint_role, PermissionName=perm_name)

    def seed_users(self):
        self.stdout.write('Seeding Users...')
        users_data = [
            ('admin_user', 'admin@factory.com', 'Admin'),
            ('prod_manager_1', 'prod1@factory.com', 'Production Manager'),
            ('qc_lead', 'qc@factory.com', 'Quality Control'),
            ('floor_sup_1', 'sup1@factory.com', 'Floor Supervisor'),
            ('sales_pro', 'sales1@factory.com', 'Sales Representative'),
            ('sales_exec_1', 'sales2@factory.com', 'Sales Representative'),
            ('maint_lead', 'maint@factory.com', 'Maintenance Engineer'),
            ('inv_clerk_1', 'inv@factory.com', 'Inventory Clerk'),
            ('hr_head', 'hr@factory.com', 'HR Manager'),
            ('finance_chief', 'finance@factory.com', 'Finance Director'),
        ]
        
        for username, email, role in users_data:
            if not User.objects.filter(Username=username).exists():
                User.objects.create(
                    Username=username,
                    PasswordHash='pbkdf2_sha256$fixed_hash_for_testing',
                    Email=email,
                    Role=role
                )

    def seed_employees(self):
        self.stdout.write('Seeding Employees...')
        employees_list = [
            ("James", "Smith", "j.smith@factory.com", "555-0101", "Plant Manager", "Executive", 120000, date(2020, 1, 15)),
            ("Mary", "Johnson", "m.johnson@factory.com", "555-0102", "Production Planner", "Production", 85000, date(2021, 6, 1)),
            ("Robert", "Williams", "r.williams@factory.com", "555-0103", "CNC Operator", "Assembly", 55000, date(2023, 10, 20)),
            ("Patricia", "Brown", "p.brown@factory.com", "555-0104", "Quality Inspector", "Quality Assurance", 62000, date(2023, 5, 12)),
            ("John", "Jones", "j.jones@factory.com", "555-0105", "Maintenance Lead", "Maintenance", 75000, date(2022, 3, 10)),
            ("Jennifer", "Garcia", "j.garcia@factory.com", "555-0106", "Safety Officer", "Operations", 70000, date(2024, 1, 5)),
            ("Michael", "Miller", "m.miller@factory.com", "555-0107", "Logistics Specialist", "Supply Chain", 58000, date(2022, 11, 15)),
            ("Linda", "Davis", "l.davis@factory.com", "555-0108", "Procurement Manager", "Supply Chain", 92000, date(2021, 9, 30)),
            ("David", "Rodriguez", "d.rodriguez@factory.com", "555-0109", "Assembly Supervisor", "Assembly", 68000, date(2021, 4, 15)),
            ("Elizabeth", "Martinez", "e.martinez@factory.com", "555-0110", "R&D Engineer", "Engineering", 105000, date(2024, 2, 1)),
            ("William", "Hernandez", "w.hernandez@factory.com", "555-0111", "Welder First Class", "Assembly", 52000, date(2020, 12, 10)),
            ("Barbara", "Lopez", "b.lopez@factory.com", "555-0112", "HR Generalist", "Human Resources", 65000, date(2023, 8, 22)),
            ("Richard", "Gonzalez", "r.gonzalez@factory.com", "555-0113", "Financial Controller", "Finance", 115000, date(2019, 11, 5)),
            ("Susan", "Wilson", "s.wilson@factory.com", "555-0114", "Sales Manager", "Sales", 95000, date(2023, 1, 10)),
            ("Joseph", "Anderson", "j.anderson@factory.com", "555-0115", "Customer Success", "Sales", 54000, date(2023, 12, 1)),
        ]

        for fn, ln, em, ph, jt, dp, sal, hire_date in employees_list:
            Employee.objects.get_or_create(
                Email=em,
                defaults={
                    'FirstName': fn,
                    'LastName': ln,
                    'Phone': ph,
                    'HireDate': hire_date,
                    'JobTitle': jt,
                    'Department': dp,
                    'Salary': Decimal(sal)
                }
            )

    def seed_projects(self):
        self.stdout.write('Seeding Projects...')
        projects_data = [
            ('Assembly Line Alpha Upgrade', 150000, date(2024, 4, 1), date(2024, 8, 30)),
            ('ISO 9001 Compliance Audit', 45000, date(2024, 5, 1), date(2024, 6, 30)),
            ('New Prototype: EV Engine Bracket', 250000, date(2024, 3, 15), date(2024, 9, 15)),
            ('Warehouse Automation Implementation', 350000, date(2024, 1, 10), date(2024, 11, 20)),
            ('Solar Panel Energy Initiative', 500000, date(2024, 2, 1), date(2024, 12, 1)),
            ('Q3 Quality Improvement Training', 25000, date(2024, 7, 1), date(2024, 9, 30)),
            ('Supply Chain Optimization Study', 60000, date(2024, 3, 1), date(2024, 8, 15)),
            ('Employee Safety Program 2024', 15000, date(2024, 1, 15), date(2024, 12, 15)),
            ('Cloud ERP System Migration', 420000, date(2023, 11, 1), date(2024, 10, 31)),
            ('Machine Tool Calibration Cycle', 30000, date(2024, 5, 1), date(2024, 5, 31)),
        ]
        for name, budget, start, end in projects_data:
            Project.objects.get_or_create(
                ProjectName=name,
                defaults={
                    'StartDate': start,
                    'EndDate': end,
                    'Status': ProjectStatus.IN_PROGRESS,
                    'Budget': Decimal(budget)
                }
            )

    def seed_tasks(self):
        self.stdout.write('Seeding Tasks...')
        proj = Project.objects.first()
        emp = Employee.objects.first()
        
        tasks_list = [
            ('Initial Equipment Inspection', TaskStatus.COMPLETED, date(2024, 5, 1), date(2024, 5, 5)),
            ('Safety Sensor Calibration', TaskStatus.IN_PROGRESS, date(2024, 5, 6), date(2024, 5, 20)),
            ('PLC Logic Programming', TaskStatus.PENDING, date(2024, 6, 1), date(2024, 6, 15)),
            ('Final Conveyor Stress Test', TaskStatus.PENDING, date(2024, 7, 1), date(2024, 7, 10)),
            ('Document Review: SOPs', TaskStatus.COMPLETED, date(2024, 5, 2), date(2024, 5, 10)),
            ('On-site Facility Walkthrough', TaskStatus.IN_PROGRESS, date(2024, 5, 15), date(2024, 5, 16)),
            ('Corrective Action Plan Drafting', TaskStatus.PENDING, date(2024, 6, 1), date(2024, 6, 5)),
            ('CAD Design Draft V1', TaskStatus.COMPLETED, date(2024, 4, 1), date(2024, 4, 15)),
            ('Material Strength Simulation', TaskStatus.IN_PROGRESS, date(2024, 5, 1), date(2024, 5, 30)),
            ('Prototype Casting Phase 1', TaskStatus.PENDING, date(2024, 6, 10), date(2024, 6, 25)),
        ]
        for name, status, start, due in tasks_list:
            Task.objects.create(
                ProjectID=proj, AssignedTo=emp, TaskName=name, 
                StartDate=start, DueDate=due, Status=status
            )
        
        # Machine Tool Calibration Cycle (Project ID 10)
        proj10 = Project.objects.get(pk=10)
        tasks_list_proj10 = [
            ('Calibration Baseline Measurement', TaskStatus.COMPLETED,   date(2024, 4, 1),  date(2024, 4, 5)),
            ('Tool Alignment Verification',      TaskStatus.IN_PROGRESS, date(2024, 4, 6),  date(2024, 4, 20)),
            ('Spindle Speed Calibration',        TaskStatus.IN_PROGRESS, date(2024, 4, 21), date(2024, 5, 5)),
            ('Tolerance Testing & Logging',      TaskStatus.PENDING,     date(2024, 5, 6),  date(2024, 5, 20)),
            ('Final Sign-off & Documentation',   TaskStatus.PENDING,     date(2024, 5, 21), date(2024, 5, 31)),
        ]
        for name, status, start, due in tasks_list_proj10:
            Task.objects.create(
                ProjectID=proj10, AssignedTo=emp, TaskName=name,
                StartDate=start, DueDate=due, Status=status
            )
        
        # EV Engine Bracket (Project ID 3) — seed for overdue_task_reassignment
        proj3 = Project.objects.get(pk=3)
        emp = Employee.objects.first()

        tasks_list_proj3 = [
            ('Bracket CAD Model Review',        TaskStatus.PENDING,     date(2024, 3, 1),  date(2024, 3, 15)),
            ('Material Sourcing: Aluminium',    TaskStatus.PENDING,     date(2024, 3, 10), date(2024, 3, 25)),
            ('Weld Joint Stress Analysis',      TaskStatus.IN_PROGRESS, date(2024, 3, 20), date(2024, 4, 5)),
            ('Prototype Assembly Run 1',        TaskStatus.PENDING,     date(2024, 4, 1),  date(2024, 4, 20)),
            ('QA Dimensional Inspection',       TaskStatus.IN_PROGRESS, date(2024, 4, 10), date(2024, 4, 30)),
        ]
        for name, status, start, due in tasks_list_proj3:
            Task.objects.create(
                ProjectID=proj3, AssignedTo=emp, TaskName=name,
                StartDate=start, DueDate=due, Status=status
            )
    

    def seed_payroll(self):
        self.stdout.write('Seeding Payroll...')
        emp = Employee.objects.first()
        
        payrolls = [
            (Decimal('8500.00'), date(2023, 11, 1)), (Decimal('8500.00'), date(2023, 12, 1)),
            (Decimal('8500.00'), date(2024, 1, 1)), (Decimal('8500.00'), date(2024, 2, 1)),
            (Decimal('8500.00'), date(2024, 3, 1)), (Decimal('8500.00'), date(2024, 4, 1)),
            (Decimal('8500.00'), date(2024, 5, 1)), (Decimal('8500.00'), date(2024, 6, 1)),
            (Decimal('8500.00'), date(2024, 7, 1)), (Decimal('8500.00'), date(2024, 8, 1)),
        ]
        for sal, p_date in payrolls:
            Payroll.objects.create(EmployeeID=emp, Salary=sal, PayDate=p_date)

    def seed_product_categories(self):
        self.stdout.write('Seeding Categories...')
        for cat in ['Raw Metals', 'Hydraulics', 'Electronics', 'Packaging', 'Fasteners']:
            ProductCategory.objects.get_or_create(CategoryName=cat)

    def seed_suppliers(self):
        self.stdout.write('Seeding Suppliers...')
        sups = [
            ('Titan Steel', 'Marcus Aurelius', 'sales@titansteel.com', '800-111-2222'),
            ('Fluid Dynamics', 'Sarah Connor', 'support@fluiddyn.com', '800-333-4444'),
            ('ElectroComponents Inc.', 'Nikola Tesla', 'orders@electrocomp.com', '800-555-1234'),
            ('PackRight Solutions', 'Amanda Box', 'service@packright.com', '800-555-5678'),
            ('Global Fasteners Ltd', 'John Nut', 'sales@globalfast.com', '800-555-9012'),
        ]
        for name, contact, email, phone in sups:
            Supplier.objects.get_or_create(SupplierName=name, ContactName=contact, ContactEmail=email, Phone=phone)

    def seed_products(self):
        self.stdout.write('Seeding Products...')
        cat = ProductCategory.objects.first()
        sup = Supplier.objects.first()
        
        products_data = [
            ('STL-PLATE-01', 'Grade A Steel Plate', 500, '125.50'),
            ('HYD-VALVE-05', 'High Pressure Valve', 120, '450.00'),
            ('ELEC-BOARD-12', 'Control Circuit Board', 85, '210.75'),
            ('PKG-BOX-L', 'Large Heavy Duty Shipping Box', 2500, '4.25'),
            ('FST-BOLT-M8', 'M8 Stainless Steel Bolt Box (100x)', 150, '12.50'),
            ('LUB-OIL-50', 'Synthetic Machine Oil 50L Drum', 40, '180.00'),
            ('SFT-GLV-XL', 'Kevlar Safety Gloves XL', 300, '18.99'),
            ('MCH-BRG-6204', 'Deep Groove Ball Bearing 6204', 600, '8.45'),
            ('TOL-WRNCH-S', 'Standard Metric Wrench Set', 45, '65.00'),
            ('PNU-CYL-100', 'Pneumatic Cylinder 100mm Stroke', 30, '135.20'),
            ('POL-SHT-3MM', 'Polycarbonate Clear Sheet 3mm', 200, '45.00'),
        ]
        for sku, name, qty, price in products_data:
            Product.objects.get_or_create(
                SKU=sku, ProductName=name, CategoryID=cat, SupplierID=sup,
                Quantity=qty, Price=Decimal(price)
            )

    def seed_stock_movements(self):
        self.stdout.write('Seeding Stock Movements...')
        prod = Product.objects.first()
        
        movements = [
            (200, StockMovementType.IN, datetime(2023, 11, 5, 9, 30)),
            (-50, StockMovementType.OUT, datetime(2023, 11, 15, 14, 0)),
            (-10, StockMovementType.OUT, datetime(2023, 11, 20, 10, 0)),
            (150, StockMovementType.IN, datetime(2023, 12, 2, 11, 0)),
            (-80, StockMovementType.OUT, datetime(2023, 12, 18, 16, 30)),
            (5, StockMovementType.IN, datetime(2023, 12, 22, 13, 0)),
            (300, StockMovementType.IN, datetime(2024, 1, 10, 8, 45)),
            (-100, StockMovementType.OUT, datetime(2024, 1, 25, 15, 0)),
            (-40, StockMovementType.OUT, datetime(2024, 2, 5, 9, 0)),
            (-20, StockMovementType.OUT, datetime(2024, 2, 14, 11, 20)),
            (50, StockMovementType.IN, datetime(2024, 2, 20, 14, 10)),
            (250, StockMovementType.IN, datetime(2024, 3, 2, 10, 0)),
            (-75, StockMovementType.OUT, datetime(2024, 3, 15, 13, 30)),
            (-60, StockMovementType.OUT, datetime(2024, 3, 28, 16, 0)),
            (-15, StockMovementType.OUT, datetime(2024, 4, 4, 10, 15)),
        ]
        for qty_chg, m_type, dt in movements:
            StockMovement.objects.create(
                ProductID=prod, QuantityChange=qty_chg, MovementType=m_type, MovementDate=timezone.make_aware(dt)
            )

        prod2 = Product.objects.get(pk=2)
        movements_prod2 = [
            (200,  StockMovementType.IN,  datetime(2024, 3, 2,  10, 0)),
            (-75,  StockMovementType.OUT, datetime(2024, 3, 15, 13, 30)),
            (-60,  StockMovementType.OUT, datetime(2024, 3, 28, 16, 0)),
            (150,  StockMovementType.IN,  datetime(2024, 4, 5,  9, 0)),
            (-30,  StockMovementType.OUT, datetime(2024, 4, 18, 11, 0)),
            (100,  StockMovementType.IN,  datetime(2024, 5, 1,  8, 30)),
            (-35,  StockMovementType.OUT, datetime(2024, 5, 14, 14, 0)),
        ]
        for qty_chg, m_type, dt in movements_prod2:
            StockMovement.objects.create(
                ProductID=prod2, QuantityChange=qty_chg, MovementType=m_type,
                MovementDate=timezone.make_aware(dt)
            )
            

    def seed_customers(self):
        self.stdout.write('Seeding Customers...')
        customers_data = [
            ('Global Motors Corp', 'procurement@globalmotors.com', '555-9000', 'Detroit Hub'),
            ('AeroSpace Dynamics', 'supply@aerospace.com', '555-8001', 'Houston Facility'),
            ('TechBuild Industries', 'purchasing@techbuild.com', '555-8002', 'Silicon Valley Park'),
            ('HeavyDuty Machines Ltd', 'orders@heavyduty.com', '555-8003', 'Chicago Industrial Yard'),
            ('Marine Explorers Inc.', 'logistics@marineexp.com', '555-8004', 'Miami Port Authority'),
        ]
        for name, email, phone, addr in customers_data:
            Customer.objects.get_or_create(CustomerName=name, Email=email, Phone=phone, Address=addr)

    def seed_leads(self):
        self.stdout.write('Seeding Leads...')
        cust = Customer.objects.first()
        leads_data = [
            ('Website Form', LeadStatus.NEW, 'Requested a bulk quote for Q3'),
            ('Trade Show', LeadStatus.CONTACTED, 'Met at the Chicago Expo'),
            ('Cold Call', LeadStatus.QUALIFIED, 'Interested in our new steel alloy'),
            ('Referral', LeadStatus.PROPOSAL, 'Referred by TechBuild Industries'),
            ('LinkedIn', LeadStatus.NEGOTIATION, 'Currently reviewing pricing contract'),
            ('Email Campaign', LeadStatus.LOST, 'Decided to go with a competitor'),
            ('Website Form', LeadStatus.NEW, 'Needs a rush order on hydraulics'),
            ('Trade Show', LeadStatus.CONTACTED, 'Emailed product catalog'),
            ('Cold Call', LeadStatus.QUALIFIED, 'Arranging an on-site visit'),
            ('Referral', LeadStatus.LOST, 'Budget constraints for this year'),
        ]
        for src, status, notes in leads_data:
            Lead.objects.get_or_create(CustomerID=cust, LeadSource=src, Status=status, Notes=notes)

    def seed_sales_orders(self):
        self.stdout.write('Seeding Sales Orders...')
        cust = Customer.objects.first()
        orders_data = [
            (datetime(2024, 1, 15, 10, 0), '45000.00', SalesOrderStatus.DELIVERED),
            (datetime(2024, 2, 10, 11, 0), '125000.50', SalesOrderStatus.DELIVERED),
            (datetime(2024, 3, 5, 9, 30), '18200.00', SalesOrderStatus.SHIPPED),
            (datetime(2024, 3, 22, 14, 15), '67500.00', SalesOrderStatus.SHIPPED),
            (datetime(2024, 4, 1, 16, 0), '34000.00', SalesOrderStatus.PROCESSING),
            (datetime(2024, 4, 15, 8, 45), '89000.75', SalesOrderStatus.PROCESSING),
            (datetime(2024, 4, 28, 10, 20), '12000.00', SalesOrderStatus.PENDING),
            (datetime(2024, 5, 2, 13, 10), '250000.00', SalesOrderStatus.PENDING),
            (datetime(2024, 5, 4, 15, 30), '5400.00', SalesOrderStatus.PENDING),
            (datetime(2024, 5, 5, 11, 45), '41000.25', SalesOrderStatus.PENDING),
            (datetime(2024, 5, 6, 9, 0), '15000.00', SalesOrderStatus.PENDING),
            (datetime(2024, 5, 6, 14, 0), '9200.00', SalesOrderStatus.PENDING),
            (datetime(2024, 5, 7, 10, 0), '5600.00', SalesOrderStatus.PENDING),
            (datetime(2024, 5, 8, 11, 0), '7200.00', SalesOrderStatus.PENDING),
            (datetime(2024, 5, 9, 12, 0), '8800.00', SalesOrderStatus.PENDING),
        ]
        for dt, amount, status in orders_data:
            SalesOrder.objects.create(CustomerID=cust, OrderDate=timezone.make_aware(dt), TotalAmount=Decimal(amount), Status=status)

    def seed_sales_order_details(self):
        self.stdout.write('Seeding Sales Order Details (15 entries)...')
        orders = list(SalesOrder.objects.all()[:15])
        prod = Product.objects.first()
        
        for i, order in enumerate(orders):
            qty = (i + 1) * 10
            unit_price = Decimal('100.00')
            total = qty * unit_price
            SalesOrderDetail.objects.create(
                OrderID=order, ProductID=prod, Quantity=qty,
                UnitPrice=unit_price, Total=total
            )

    def seed_purchase_orders(self):
        self.stdout.write('Seeding Purchase Orders...')
        sup = Supplier.objects.first()
        pos_data = [
            (datetime(2024, 1, 5, 9, 0), PurchaseOrderStatus.RECEIVED),
            (datetime(2024, 2, 12, 10, 0), PurchaseOrderStatus.RECEIVED),
            (datetime(2024, 3, 1, 11, 0), PurchaseOrderStatus.RECEIVED),
            (datetime(2024, 3, 20, 14, 0), PurchaseOrderStatus.APPROVED),
            (datetime(2024, 4, 2, 15, 0), PurchaseOrderStatus.APPROVED),
            (datetime(2024, 4, 10, 8, 0), PurchaseOrderStatus.SUBMITTED),
            (datetime(2024, 4, 25, 12, 0), PurchaseOrderStatus.SUBMITTED),
            (datetime(2024, 5, 1, 16, 0), PurchaseOrderStatus.DRAFT),
            (datetime(2024, 5, 3, 9, 30), PurchaseOrderStatus.DRAFT),
            (datetime(2024, 5, 4, 10, 45), PurchaseOrderStatus.DRAFT),
            (datetime(2024, 5, 5, 11, 15), PurchaseOrderStatus.DRAFT),
            (datetime(2024, 5, 6, 13, 0), PurchaseOrderStatus.DRAFT),
            (datetime(2024, 5, 7, 14, 0), PurchaseOrderStatus.DRAFT),
            (datetime(2024, 5, 8, 15, 0), PurchaseOrderStatus.DRAFT),
            (datetime(2024, 5, 9, 16, 0), PurchaseOrderStatus.DRAFT),
        ]
        for dt, status in pos_data:
            PurchaseOrder.objects.create(SupplierID=sup, OrderDate=timezone.make_aware(dt), Status=status)

    def seed_purchase_order_details(self):
        self.stdout.write('Seeding Purchase Order Details (15 entries)...')
        pos = list(PurchaseOrder.objects.all()[:15])
        prod = Product.objects.first()
        
        for i, po in enumerate(pos):
            qty = (i + 5) * 5
            unit_price = Decimal('50.00')
            total = qty * unit_price
            PurchaseOrderDetail.objects.create(
                PurchaseOrderID=po, ProductID=prod, Quantity=qty,
                UnitPrice=unit_price, Total=total
            )

    def seed_support_tickets(self):
        self.stdout.write('Seeding Support Tickets...')
        cust = Customer.objects.first()
        tickets_data = [
            ('Check status of Order #10452', SupportTicketStatus.OPEN),
            ('Valve HYD-05 failed pressure test', SupportTicketStatus.IN_PROGRESS),
            ('Amount billed does not match PO #992', SupportTicketStatus.RESOLVED),
            ('Shipment 402 is missing 5 bearings', SupportTicketStatus.OPEN),
            ('Need quote for marine-grade steel', SupportTicketStatus.CLOSED),
            ('Discuss volume discount for 2025', SupportTicketStatus.IN_PROGRESS),
            ('Solar panel frames arrived scratched', SupportTicketStatus.OPEN),
            ('Require ISO 9001 certs for batch 44', SupportTicketStatus.RESOLVED),
            ('Update shipping address for next week', SupportTicketStatus.CLOSED),
            ('Is the hydraulic pump covered for 2 years?', SupportTicketStatus.OPEN),
        ]
        for desc, status in tickets_data:
            SupportTicket.objects.create(CustomerID=cust, IssueDescription=desc, Status=status)

    def seed_budgets(self):
        self.stdout.write('Seeding Budgets...')
        budgets_data = [
            (1, 2024, 2000000.00), (2, 2024, 1500000.00), (3, 2024, 500000.00),
            (4, 2024, 1200000.00), (5, 2024, 800000.00), (6, 2024, 300000.00),
            (7, 2024, 400000.00), (8, 2024, 600000.00), (9, 2024, 350000.00),
            (10, 2024, 250000.00),
        ]
        for d_id, year, amount in budgets_data:
            Budget.objects.get_or_create(department_id=d_id, fiscal_year=year, defaults={'amount': Decimal(amount)})

    def seed_expenses(self):
        self.stdout.write('Seeding Expenses (15 entries)...')
        expense_data = [
            ('Travel', 1250.00, date(2024, 1, 10), 'Flight to Chicago Expo'),
            ('Meals', 150.00, date(2024, 1, 11), 'Client dinner out'),
            ('Office Supplies', 340.50, date(2024, 2, 5), 'Printer ink and paper'),
            ('Software', 500.00, date(2024, 2, 15), 'Annual CRM License'),
            ('Hardware', 1200.00, date(2024, 3, 1), 'New laptop for engineer'),
            ('Travel', 450.00, date(2024, 3, 20), 'Train to regional office'),
            ('Training', 800.00, date(2024, 4, 2), 'Safety compliance seminar'),
            ('Maintenance', 250.00, date(2024, 4, 10), 'HVAC repair call'),
            ('Meals', 85.00, date(2024, 4, 12), 'Team lunch catering'),
            ('Marketing', 600.00, date(2024, 5, 1), 'Online ad campaign'),
            ('Office Supplies', 120.00, date(2024, 5, 2), 'Whiteboards and markers'),
            ('Software', 150.00, date(2024, 5, 5), 'Cloud storage upgrade'),
            ('Travel', 850.00, date(2024, 5, 10), 'Flight to supplier audit'),
            ('Training', 1100.00, date(2024, 5, 15), 'Leadership workshop'),
            ('Hardware', 350.00, date(2024, 5, 20), 'Replacement monitors')
        ]
        for cat, amt, d, desc in expense_data:
            Expense.objects.create(ExpenseCategory=cat, Amount=Decimal(amt), ExpenseDate=d, Description=desc)

    def seed_expense_reports(self):
        self.stdout.write('Seeding Expense Reports (15 entries)...')
        emp = Employee.objects.first()
        reports_data = [
            (date(2024, 1, 31), 1400.00), (date(2024, 2, 28), 840.50),
            (date(2024, 3, 31), 1650.00), (date(2024, 4, 30), 1135.00),
            (date(2024, 5, 31), 2000.00), (date(2024, 6, 30), 500.00),
            (date(2024, 7, 31), 450.00), (date(2024, 8, 31), 320.00),
            (date(2024, 9, 30), 800.00), (date(2024, 10, 31), 950.00),
            (date(2024, 11, 30), 1200.00), (date(2024, 12, 31), 150.00),
            (date(2025, 1, 31), 600.00), (date(2025, 2, 28), 300.00),
            (date(2025, 3, 31), 400.00)
        ]
        for r_date, total in reports_data:
            ExpenseReport.objects.create(employee_id=emp, report_date=r_date, total_amount=Decimal(total))

    def seed_department_expenses(self):
        self.stdout.write('Seeding Department Expenses (15 entries)...')
        dept_expenses = [
            (1, date(2024, 1, 15), 5000.00, 'Machine calibration'),
            (2, date(2024, 1, 20), 1200.00, 'CAD Software seats'),
            (3, date(2024, 2, 5), 800.00, 'Testing chemical reagents'),
            (4, date(2024, 2, 10), 450.00, 'Warehouse shelving parts'),
            (5, date(2024, 3, 1), 2500.00, 'Trade show booth rental'),
            (6, date(2024, 3, 15), 300.00, 'Recruiting site subscriptions'),
            (7, date(2024, 4, 2), 600.00, 'Tax audit software module'),
            (8, date(2024, 4, 20), 1500.00, 'Forklift maintenance'),
            (1, date(2024, 5, 1), 3200.00, 'Safety gear bulk order'),
            (2, date(2024, 5, 5), 900.00, '3D Printer filament'),
            (3, date(2024, 5, 10), 400.00, 'Micrometer replacements'),
            (4, date(2024, 5, 15), 1100.00, 'Pallet jack repair'),
            (5, date(2024, 5, 20), 850.00, 'Client gift baskets'),
            (6, date(2024, 5, 25), 500.00, 'Employee wellness program'),
            (7, date(2024, 5, 30), 200.00, 'Office stationary restock')
        ]
        for d_id, d_date, amt, desc in dept_expenses:
            DepartmentExpense.objects.create(department_id=d_id, expense_date=d_date, amount=Decimal(amt), description=desc)

    def seed_invoice_standards_and_items(self):
        self.stdout.write('Seeding Invoice Standards and Items (15 entries each)...')
        prod = Product.objects.first()
        
        for i in range(15):
            inv = InvoiceStandard.objects.create(
                order_id=1000 + i,
                invoice_date=date(2024, 1, 1) + timezone.timedelta(days=i*5),
                due_date=date(2024, 1, 31) + timezone.timedelta(days=i*5),
                total_amount=Decimal(1500.00 + (i * 100))
            )
            InvoiceItem.objects.create(
                invoice_id=inv,
                product_id=prod,
                quantity=10 + i,
                price=Decimal('150.00')
            )

    def seed_vendor_order_details(self):
        self.stdout.write('Seeding Vendor Order Details (15 entries)...')
        prod = Product.objects.first()
        for i in range(15):
            VendorOrderDetail.objects.create(
                vendor_order_id=2000 + i,
                product_id=prod,
                quantity=100 + (i * 10),
                price=Decimal('45.00')
            )

    def seed_invoices_main_and_payments(self):
        self.stdout.write('Seeding Main Invoices and Payments (15 entries each)...')
        orders = list(SalesOrder.objects.all()[:15])
        
        payment_methods = [
            PaymentMethod.BANK_TRANSFER, PaymentMethod.CREDIT_CARD, PaymentMethod.CASH,
            PaymentMethod.PAYPAL, PaymentMethod.BANK_TRANSFER, PaymentMethod.CREDIT_CARD,
            PaymentMethod.BANK_TRANSFER, PaymentMethod.CASH, PaymentMethod.PAYPAL,
            PaymentMethod.CREDIT_CARD, PaymentMethod.BANK_TRANSFER, PaymentMethod.PAYPAL,
            PaymentMethod.CASH, PaymentMethod.CREDIT_CARD, PaymentMethod.BANK_TRANSFER
        ]

        for i, order in enumerate(orders[:13]):
            inv = InvoiceMain.objects.create(
                OrderID=order,
                InvoiceDate=order.OrderDate,
                TotalAmount=order.TotalAmount,
                PaidAmount=order.TotalAmount,
                DueDate=order.OrderDate.date() + timezone.timedelta(days=30),
                Status=InvoiceStatus.PAID
            )
            
            Payment.objects.create(
                InvoiceID=inv,
                PaymentDate=order.OrderDate + timezone.timedelta(days=5),
                Amount=order.TotalAmount,
                PaymentMethod=payment_methods[i]
            )

    def seed_system_reports(self):
        self.stdout.write('Seeding System Reports (15 entries)...')
        reports_data = [
            'Annual Production Output 2023', 'Q1 Inventory Valuation', 
            'Q1 Quality Defect Analysis', 'Monthly Sales Summary - April', 
            'Supplier Performance Metrics YTD', 'Maintenance Downtime Log April', 
            'Employee Safety Incident Report Q1', 'R&D Expenditure Tracking', 
            'Active Customer Tickets Open > 48h', 'Warehouse Capacity Heatmap',
            'Q2 Projected Cashflow', 'Monthly Payroll Overview - May',
            'IT Hardware Lifecycle Report', 'Logistics Fuel Surcharge Analysis',
            'Customer Satisfaction Survey Q1'
        ]
        for r_name in reports_data:
            SystemReport.objects.create(ReportName=r_name)

    def seed_audit_logs(self):
        self.stdout.write('Seeding Audit Logs (15 entries)...')
        user = User.objects.first()
        logs_data = [
            'System Initialization and Role Setup', 'Mass Employee Data Import',
            'Created Project: Assembly Line Alpha Upgrade', 'Uploaded Quality Standards Document V2',
            'Created Lead: Regional Aviation Group', 'Converted Lead to Customer: Global Motors Corp',
            'Password Reset for User "floor_sup_1"', 'Approved Purchase Order PO-1029',
            'Failed Inspection Report: Batch #44', 'Database Backup Completed Successfully',
            'Shift Schedule Updated for May', 'Generated Quote #5502 for Defense Contractors LLC',
            'Issued Certificate of Analysis for Order #882', 'Granted "Reporting" permission to hr_head',
            'Marked Task "Initial Equipment Inspection" as Completed'
        ]
        for action in logs_data:
            AuditLog.objects.create(UserID=user, Action=action)
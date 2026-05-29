from datetime import datetime, date
from django.forms.models import model_to_dict
from core.models import Employee, Payroll, ExpenseReport

def _serialize(instance) -> dict:
    data = model_to_dict(instance)
    for field in instance._meta.fields:
        val = getattr(instance, field.name)
        if isinstance(val, (date, datetime)):
            data[field.name] = val.isoformat()
    return data

# ── HR ──────────────────────────────────────────────────
# Model: Employee, Payroll, ExpenseReport

def get_employee(employee_id: int) -> dict:
    """Fetch a single employee record."""
    try:
        employee = Employee.objects.get(pk=employee_id)
        return _serialize(employee)
    except Employee.DoesNotExist:
        raise ValueError(f"Employee with id {employee_id} not found")

def list_employees(department: str = None, job_title: str = None) -> list:
    """Fetch multiple employee records with optional filters."""
    qs = Employee.objects.all()
    if department is not None:
        qs = qs.filter(Department=department)
    if job_title is not None:
        qs = qs.filter(JobTitle=job_title)
    return [_serialize(e) for e in qs]

def update_employee(employee_id: int, **fields) -> dict:
    """Update an existing employee record."""
    ALLOWED = {'FirstName', 'LastName', 'Email', 'Phone', 'JobTitle', 'Department', 'HireDate', 'Salary'}
    invalid = set(fields.keys()) - ALLOWED
    if invalid:
        raise ValueError(f"Invalid fields: {invalid}. Allowed: {ALLOWED}")
    
    try:
        employee = Employee.objects.get(pk=employee_id)
    except Employee.DoesNotExist:
        raise ValueError(f"Employee with id {employee_id} not found")

    if 'HireDate' in fields and isinstance(fields['HireDate'], str):
        fields['HireDate'] = date.fromisoformat(fields['HireDate'])
        
    for k, v in fields.items():
        setattr(employee, k, v)
    employee.save()
    return _serialize(employee)

def create_payroll(employee_id: int, salary: float, pay_date: str) -> dict:
    """Create a new payroll record."""
    try:
        employee = Employee.objects.get(pk=employee_id)
    except Employee.DoesNotExist:
        raise ValueError(f"Employee with id {employee_id} not found")
        
    payroll = Payroll.objects.create(
        EmployeeID=employee,
        Salary=salary,
        PayDate=date.fromisoformat(pay_date)
    )
    return _serialize(payroll)

def get_payroll(employee_id: int, month: str = None) -> list:
    """Fetch payroll records for an employee, optionally filtered by month."""
    try:
        employee = Employee.objects.get(pk=employee_id)
    except Employee.DoesNotExist:
        raise ValueError(f"Employee with id {employee_id} not found")
        
    qs = Payroll.objects.filter(EmployeeID=employee)
    if month is not None:
        year, m = map(int, month.split('-'))
        qs = qs.filter(PayDate__year=year, PayDate__month=m)
    return [_serialize(p) for p in qs]

def list_payrolls(pay_date: str = None) -> list:
    """Fetch payroll records for all employees, optionally filtered by date."""
    qs = Payroll.objects.all()
    if pay_date is not None:
        qs = qs.filter(PayDate=date.fromisoformat(pay_date))
    return [_serialize(p) for p in qs]

def create_expense_report(employee_id: int, report_date: str, total_amount: float) -> dict:
    """Create a new expense report."""
    try:
        employee = Employee.objects.get(pk=employee_id)
    except Employee.DoesNotExist:
        raise ValueError(f"Employee with id {employee_id} not found")
        
    report = ExpenseReport.objects.create(
        employee_id=employee,
        report_date=date.fromisoformat(report_date),
        total_amount=total_amount
    )
    return _serialize(report)

def get_expense_reports(employee_id: int = None, month: str = None) -> list:
    """Fetch expense reports, optionally filtered by employee and month."""
    qs = ExpenseReport.objects.all()
    if employee_id is not None:
        try:
            employee = Employee.objects.get(pk=employee_id)
            qs = qs.filter(employee_id=employee)
        except Employee.DoesNotExist:
            raise ValueError(f"Employee with id {employee_id} not found")
            
    if month is not None:
        year, m = map(int, month.split('-'))
        qs = qs.filter(report_date__year=year, report_date__month=m)
        
    return [_serialize(r) for r in qs]

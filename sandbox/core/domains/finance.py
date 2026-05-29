from datetime import datetime, date
from django.forms.models import model_to_dict
from core.models import InvoiceMain, Payment, Budget, Expense, DepartmentExpense, SalesOrder, InvoiceStandard, InvoiceItem
from core.models import InvoiceStatus, PaymentMethod

def _serialize(instance) -> dict:
    data = model_to_dict(instance)
    for field in instance._meta.fields:
        val = getattr(instance, field.name)
        if isinstance(val, (date, datetime)):
            data[field.name] = val.isoformat()
    return data

# ── Finance ────────────────────────────────────────────────
# Models: InvoiceMain, Payment, Budget, Expense, DepartmentExpense

def get_invoice(invoice_id: int) -> dict:
    try:
        invoice = InvoiceMain.objects.get(pk=invoice_id)
        return _serialize(invoice)
    except InvoiceMain.DoesNotExist:
        raise ValueError(f"InvoiceMain with id {invoice_id} not found")

def list_invoices(status: str = None, due_before: str = None) -> list:
    qs = InvoiceMain.objects.all()
    if status is not None:
        valid_statuses = [c[0] for c in InvoiceStatus.choices]
        if status not in valid_statuses:
            raise ValueError(f"Invalid status '{status}'. Must be one of: {valid_statuses}")
        qs = qs.filter(Status=status)
    if due_before is not None:
        qs = qs.filter(DueDate__lt=date.fromisoformat(due_before))
    return [_serialize(i) for i in qs]

def update_invoice(invoice_id: int, **fields) -> dict:
    ALLOWED = {'OrderID', 'InvoiceDate', 'TotalAmount', 'PaidAmount', 'DueDate', 'Status'}
    invalid = set(fields.keys()) - ALLOWED
    if invalid:
        raise ValueError(f"Invalid fields: {invalid}. Allowed: {ALLOWED}")

    if 'Status' in fields:
        valid_statuses = [c[0] for c in InvoiceStatus.choices]
        if fields['Status'] not in valid_statuses:
            raise ValueError(f"Invalid status '{fields['Status']}'. Must be one of: {valid_statuses}")

    try:
        invoice = InvoiceMain.objects.get(pk=invoice_id)
    except InvoiceMain.DoesNotExist:
        raise ValueError(f"InvoiceMain with id {invoice_id} not found")

    if 'OrderID' in fields:
        try:
            order = SalesOrder.objects.get(pk=fields['OrderID'])
            fields['OrderID'] = order
        except SalesOrder.DoesNotExist:
            raise ValueError(f"SalesOrder with id {fields['OrderID']} not found")

    if 'InvoiceDate' in fields and isinstance(fields['InvoiceDate'], str):
        fields['InvoiceDate'] = datetime.fromisoformat(fields['InvoiceDate']+" 00:00:00+00:00")
    if 'DueDate' in fields and isinstance(fields['DueDate'], str):
        fields['DueDate'] = date.fromisoformat(fields['DueDate'])

    for k, v in fields.items():
        setattr(invoice, k, v)
    invoice.save()
    return _serialize(invoice)

def create_payment(invoice_id: int, payment_date: str, amount: float, payment_method: str) -> dict:
    try:
        invoice = InvoiceMain.objects.get(pk=invoice_id)
    except InvoiceMain.DoesNotExist:
        raise ValueError(f"InvoiceMain with id {invoice_id} not found")

    valid_methods = [c[0] for c in PaymentMethod.choices]
    if payment_method not in valid_methods:
        raise ValueError(f"Invalid payment '{payment_method}'. Must be one of: {valid_methods}")

    payment = Payment.objects.create(
        InvoiceID=invoice,
        PaymentDate=datetime.fromisoformat(payment_date + " 00:00:00+00:00"),
        Amount=amount,
        PaymentMethod=payment_method
    )
    return _serialize(payment)

def get_payments(invoice_id: int) -> list:
    try:
        invoice = InvoiceMain.objects.get(pk=invoice_id)
    except InvoiceMain.DoesNotExist:
        raise ValueError(f"InvoiceMain with id {invoice_id} not found")
        
    qs = Payment.objects.filter(InvoiceID=invoice)
    return [_serialize(p) for p in qs]

def get_budget(department_id: int, fiscal_year: int) -> dict:
    try:
        budget = Budget.objects.get(department_id=department_id, fiscal_year=fiscal_year)
        return _serialize(budget)
    except Budget.DoesNotExist:
        raise ValueError(f"Budget with department_id {department_id} and fiscal_year {fiscal_year} not found")

def update_budget(budget_id: int, amount: float) -> dict:
    try:
        budget = Budget.objects.get(pk=budget_id)
    except Budget.DoesNotExist:
        raise ValueError(f"Budget with id {budget_id} not found")
        
    budget.amount = amount
    budget.save()
    return _serialize(budget)

def create_expense(expense_category: str, amount: float, expense_date: str, description: str) -> dict:
    expense = Expense.objects.create(
        ExpenseCategory=expense_category,
        Amount=amount,
        ExpenseDate=date.fromisoformat(expense_date),
        Description=description
    )
    return _serialize(expense)

def list_expenses(category: str = None, date_from: str = None, date_to: str = None) -> list:
    qs = Expense.objects.all()
    if category is not None:
        qs = qs.filter(ExpenseCategory=category)
    if date_from is not None:
        qs = qs.filter(ExpenseDate__gte=date.fromisoformat(date_from))
    if date_to is not None:
        qs = qs.filter(ExpenseDate__lte=date.fromisoformat(date_to))
    return [_serialize(e) for e in qs]

def get_department_expenses(department_id: int, date_from: str = None, date_to: str = None) -> list:
    qs = DepartmentExpense.objects.filter(department_id=department_id)
    if date_from is not None:
        qs = qs.filter(expense_date__gte=date.fromisoformat(date_from))
    if date_to is not None:
        qs = qs.filter(expense_date__lte=date.fromisoformat(date_to))
    return [_serialize(de) for de in qs]

def create_department_expense(department_id: int, expense_date: str, amount: float, description: str) -> dict:
    de = DepartmentExpense.objects.create(
        department_id=department_id,
        expense_date=date.fromisoformat(expense_date),
        amount=amount,
        description=description
    )
    return _serialize(de)

def create_budget(department_id: int, fiscal_year: int, amount: float) -> dict:
    budget = Budget.objects.create(
        department_id=department_id,
        fiscal_year=fiscal_year,
        amount=amount
    )
    return _serialize(budget)

def get_expense(expense_id: int) -> dict:
    try:
        expense = Expense.objects.get(pk=expense_id)
        return _serialize(expense)
    except Expense.DoesNotExist:
        raise ValueError(f"Expense with id {expense_id} not found")

def get_department_expense(expense_id: int) -> dict:
    try:
        de = DepartmentExpense.objects.get(pk=expense_id)
        return _serialize(de)
    except DepartmentExpense.DoesNotExist:
        raise ValueError(f"DepartmentExpense with id {expense_id} not found")

def get_invoice_standard(invoice_id: int) -> dict:
    try:
        invoice = InvoiceStandard.objects.get(pk=invoice_id)
        return _serialize(invoice)
    except InvoiceStandard.DoesNotExist:
        raise ValueError(f"InvoiceStandard with id {invoice_id} not found")

def list_invoice_items(invoice_id: int) -> list:
    try:
        invoice = InvoiceStandard.objects.get(pk=invoice_id)
    except InvoiceStandard.DoesNotExist:
        raise ValueError(f"InvoiceStandard with id {invoice_id} not found")
        
    qs = InvoiceItem.objects.filter(invoice_id=invoice)
    return [_serialize(item) for item in qs]

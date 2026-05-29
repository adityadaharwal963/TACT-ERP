from datetime import datetime, date
from django.forms.models import model_to_dict
from core.models import Customer, SalesOrder, SalesOrderDetail, Lead, Product
from core.models import SalesOrderStatus, LeadStatus

def _serialize(instance) -> dict:
    data = model_to_dict(instance)
    for field in instance._meta.fields:
        val = getattr(instance, field.name)
        if isinstance(val, (date, datetime)):
            data[field.name] = val.isoformat()
    return data

# ── Sales ──────────────────────────────────────────────────
# Models: Customer, SalesOrder, SalesOrderDetail, Lead

def get_customer(customer_id: int) -> dict:
    try:
        customer = Customer.objects.get(pk=customer_id)
        return _serialize(customer)
    except Customer.DoesNotExist:
        raise ValueError(f"Customer with id {customer_id} not found")

def list_customers() -> list:
    qs = Customer.objects.all()
    return [_serialize(c) for c in qs]

def create_customer(customer_name: str, email: str, phone: str, address: str) -> dict:
    customer = Customer.objects.create(
        CustomerName=customer_name,
        Email=email,
        Phone=phone,
        Address=address
    )
    return _serialize(customer)

def update_customer(customer_id: int, **fields) -> dict:
    ALLOWED = {'CustomerName', 'Email', 'Phone', 'Address'}
    invalid = set(fields.keys()) - ALLOWED
    if invalid:
        raise ValueError(f"Invalid fields: {invalid}. Allowed: {ALLOWED}")

    try:
        customer = Customer.objects.get(pk=customer_id)
    except Customer.DoesNotExist:
        raise ValueError(f"Customer with id {customer_id} not found")

    for k, v in fields.items():
        setattr(customer, k, v)
    customer.save()
    return _serialize(customer)

def create_sales_order(customer_id: int, order_date: str, total_amount: float, status: str) -> dict:
    try:
        customer = Customer.objects.get(pk=customer_id)
    except Customer.DoesNotExist:
        raise ValueError(f"Customer with id {customer_id} not found")

    valid_statuses = [c[0] for c in SalesOrderStatus.choices]
    if status not in valid_statuses:
        raise ValueError(f"Invalid status '{status}'. Must be one of: {valid_statuses}")

    order = SalesOrder.objects.create(
        CustomerID=customer,
        OrderDate=datetime.fromisoformat(order_date+" 00:00:00+00:00"),
        TotalAmount=total_amount,
        Status=status
    )
    return _serialize(order)

def get_sales_order(order_id: int) -> dict:
    try:
        order = SalesOrder.objects.get(pk=order_id)
        return _serialize(order)
    except SalesOrder.DoesNotExist:
        raise ValueError(f"SalesOrder with id {order_id} not found")

def list_sales_orders(customer_id: int = None, status: str = None) -> list:
    qs = SalesOrder.objects.all()
    if customer_id is not None:
        try:
            customer = Customer.objects.get(pk=customer_id)
            qs = qs.filter(CustomerID=customer)
        except Customer.DoesNotExist:
            raise ValueError(f"Customer with id {customer_id} not found")
    if status is not None:
        valid_statuses = [c[0] for c in SalesOrderStatus.choices]
        if status not in valid_statuses:
            raise ValueError(f"Invalid status '{status}'. Must be one of: {valid_statuses}")
        qs = qs.filter(Status=status)
    return [_serialize(o) for o in qs]

def update_sales_order(order_id: int, **fields) -> dict:
    ALLOWED = {'CustomerID', 'OrderDate', 'TotalAmount', 'Status'}
    invalid = set(fields.keys()) - ALLOWED
    if invalid:
        raise ValueError(f"Invalid fields: {invalid}. Allowed: {ALLOWED}")

    if 'Status' in fields:
        valid_statuses = [c[0] for c in SalesOrderStatus.choices]
        if fields['Status'] not in valid_statuses:
            raise ValueError(f"Invalid status '{fields['Status']}'. Must be one of: {valid_statuses}")

    try:
        order = SalesOrder.objects.get(pk=order_id)
    except SalesOrder.DoesNotExist:
        raise ValueError(f"SalesOrder with id {order_id} not found")

    if 'CustomerID' in fields:
        try:
            customer = Customer.objects.get(pk=fields['CustomerID'])
            fields['CustomerID'] = customer
        except Customer.DoesNotExist:
            raise ValueError(f"Customer with id {fields['CustomerID']} not found")

    if 'OrderDate' in fields and isinstance(fields['OrderDate'], str):
        fields['OrderDate'] = datetime.fromisoformat(fields['OrderDate'])

    for k, v in fields.items():
        setattr(order, k, v)
    order.save()
    return _serialize(order)

def create_sales_order_detail(order_id: int, product_id: int, quantity: int, unit_price: float, total: float) -> dict:
    try:
        order = SalesOrder.objects.get(pk=order_id)
    except SalesOrder.DoesNotExist:
        raise ValueError(f"SalesOrder with id {order_id} not found")
        
    try:
        product = Product.objects.get(pk=product_id)
    except Product.DoesNotExist:
        raise ValueError(f"Product with id {product_id} not found")

    detail = SalesOrderDetail.objects.create(
        OrderID=order,
        ProductID=product,
        Quantity=quantity,
        UnitPrice=unit_price,
        Total=total
    )
    return _serialize(detail)

def get_sales_order_details(order_id: int) -> list:
    try:
        order = SalesOrder.objects.get(pk=order_id)
    except SalesOrder.DoesNotExist:
        raise ValueError(f"SalesOrder with id {order_id} not found")
        
    qs = SalesOrderDetail.objects.filter(OrderID=order)
    return [_serialize(d) for d in qs]

def create_lead(customer_id: int, lead_source: str, status: str, notes: str) -> dict:
    try:
        customer = Customer.objects.get(pk=customer_id)
    except Customer.DoesNotExist:
        raise ValueError(f"Customer with id {customer_id} not found")

    valid_statuses = [c[0] for c in LeadStatus.choices]
    if status not in valid_statuses:
        raise ValueError(f"Invalid status '{status}'. Must be one of: {valid_statuses}")

    lead = Lead.objects.create(
        CustomerID=customer,
        LeadSource=lead_source,
        Status=status,
        Notes=notes
    )
    return _serialize(lead)

def get_lead(lead_id: int) -> dict:
    try:
        lead = Lead.objects.get(pk=lead_id)
        return _serialize(lead)
    except Lead.DoesNotExist:
        raise ValueError(f"Lead with id {lead_id} not found")

def list_leads(status: str = None, customer_id: int = None) -> list:
    qs = Lead.objects.all()
    if status is not None:
        valid_statuses = [c[0] for c in LeadStatus.choices]
        if status not in valid_statuses:
            raise ValueError(f"Invalid status '{status}'. Must be one of: {valid_statuses}")
        qs = qs.filter(Status=status)
    if customer_id is not None:
        try:
            customer = Customer.objects.get(pk=customer_id)
            qs = qs.filter(CustomerID=customer)
        except Customer.DoesNotExist:
            raise ValueError(f"Customer with id {customer_id} not found")
    return [_serialize(l) for l in qs]

def update_lead(lead_id: int, **fields) -> dict:
    ALLOWED = {'CustomerID', 'LeadSource', 'Status', 'Notes'}
    invalid = set(fields.keys()) - ALLOWED
    if invalid:
        raise ValueError(f"Invalid fields: {invalid}. Allowed: {ALLOWED}")

    if 'Status' in fields:
        valid_statuses = [c[0] for c in LeadStatus.choices]
        if fields['Status'] not in valid_statuses:
            raise ValueError(f"Invalid status '{fields['Status']}'. Must be one of: {valid_statuses}")

    try:
        lead = Lead.objects.get(pk=lead_id)
    except Lead.DoesNotExist:
        raise ValueError(f"Lead with id {lead_id} not found")

    if 'CustomerID' in fields:
        try:
            customer = Customer.objects.get(pk=fields['CustomerID'])
            fields['CustomerID'] = customer
        except Customer.DoesNotExist:
            raise ValueError(f"Customer with id {fields['CustomerID']} not found")

    for k, v in fields.items():
        setattr(lead, k, v)
    lead.save()
    return _serialize(lead)

def get_sales_order_detail(order_detail_id: int) -> dict:
    try:
        detail = SalesOrderDetail.objects.get(pk=order_detail_id)
        return _serialize(detail)
    except SalesOrderDetail.DoesNotExist:
        raise ValueError(f"SalesOrderDetail with id {order_detail_id} not found")

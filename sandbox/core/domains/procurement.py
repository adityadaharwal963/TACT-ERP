from datetime import datetime, date
from django.forms.models import model_to_dict
from core.models import Supplier, PurchaseOrder, PurchaseOrderDetail, Product, VendorOrderDetail
from core.models import PurchaseOrderStatus

def _serialize(instance) -> dict:
    data = model_to_dict(instance)
    for field in instance._meta.fields:
        val = getattr(instance, field.name)
        if isinstance(val, (date, datetime)):
            data[field.name] = val.isoformat()
    return data

# ── Procurement ────────────────────────────────────────────
# Models: Supplier, PurchaseOrder, PurchaseOrderDetail

def get_supplier(supplier_id: int) -> dict:
    try:
        supplier = Supplier.objects.get(pk=supplier_id)
        return _serialize(supplier)
    except Supplier.DoesNotExist:
        raise ValueError(f"Supplier with id {supplier_id} not found")

def list_suppliers() -> list:
    qs = Supplier.objects.all()
    return [_serialize(s) for s in qs]

def create_purchase_order(supplier_id: int, order_date: str, status: str) -> dict:
    try:
        supplier = Supplier.objects.get(pk=supplier_id)
    except Supplier.DoesNotExist:
        raise ValueError(f"Supplier with id {supplier_id} not found")

    valid_statuses = [c[0] for c in PurchaseOrderStatus.choices]
    if status not in valid_statuses:
        raise ValueError(f"Invalid status '{status}'. Must be one of: {valid_statuses}")

    order = PurchaseOrder.objects.create(
        SupplierID=supplier,
        OrderDate=datetime.fromisoformat(order_date+" 00:00:00+00:00"),
        Status=status
    )
    return _serialize(order)

def get_purchase_order(purchase_order_id: int) -> dict:
    try:
        order = PurchaseOrder.objects.get(pk=purchase_order_id)
        return _serialize(order)
    except PurchaseOrder.DoesNotExist:
        raise ValueError(f"PurchaseOrder with id {purchase_order_id} not found")

def list_purchase_orders(supplier_id: int = None, status: str = None) -> list:
    qs = PurchaseOrder.objects.all()
    if supplier_id is not None:
        try:
            supplier = Supplier.objects.get(pk=supplier_id)
            qs = qs.filter(SupplierID=supplier)
        except Supplier.DoesNotExist:
            raise ValueError(f"Supplier with id {supplier_id} not found")
            
    if status is not None:
        valid_statuses = [c[0] for c in PurchaseOrderStatus.choices]
        if status not in valid_statuses:
            raise ValueError(f"Invalid status '{status}'. Must be one of: {valid_statuses}")
        qs = qs.filter(Status=status)
        
    return [_serialize(o) for o in qs]

def update_purchase_order(purchase_order_id: int, **fields) -> dict:
    ALLOWED = {'SupplierID', 'OrderDate', 'Status'}
    invalid = set(fields.keys()) - ALLOWED
    if invalid:
        raise ValueError(f"Invalid fields: {invalid}. Allowed: {ALLOWED}")

    if 'Status' in fields:
        valid_statuses = [c[0] for c in PurchaseOrderStatus.choices]
        if fields['Status'] not in valid_statuses:
            raise ValueError(f"Invalid status '{fields['Status']}'. Must be one of: {valid_statuses}")

    try:
        order = PurchaseOrder.objects.get(pk=purchase_order_id)
    except PurchaseOrder.DoesNotExist:
        raise ValueError(f"PurchaseOrder with id {purchase_order_id} not found")

    if 'SupplierID' in fields:
        try:
            supplier = Supplier.objects.get(pk=fields['SupplierID'])
            fields['SupplierID'] = supplier
        except Supplier.DoesNotExist:
            raise ValueError(f"Supplier with id {fields['SupplierID']} not found")

    if 'OrderDate' in fields and isinstance(fields['OrderDate'], str):
        fields['OrderDate'] = datetime.fromisoformat(fields['OrderDate']+" 00:00:00+00:00")

    for k, v in fields.items():
        setattr(order, k, v)
    order.save()
    return _serialize(order)

def create_purchase_order_detail(purchase_order_id: int, product_id: int, quantity: int, unit_price: float, total: float) -> dict:
    try:
        order = PurchaseOrder.objects.get(pk=purchase_order_id)
    except PurchaseOrder.DoesNotExist:
        raise ValueError(f"PurchaseOrder with id {purchase_order_id} not found")
        
    try:
        product = Product.objects.get(pk=product_id)
    except Product.DoesNotExist:
        raise ValueError(f"Product with id {product_id} not found")

    detail = PurchaseOrderDetail.objects.create(
        PurchaseOrderID=order,
        ProductID=product,
        Quantity=quantity,
        UnitPrice=unit_price,
        Total=total
    )
    return _serialize(detail)

def get_purchase_order_details(purchase_order_id: int) -> list:
    try:
        order = PurchaseOrder.objects.get(pk=purchase_order_id)
    except PurchaseOrder.DoesNotExist:
        raise ValueError(f"PurchaseOrder with id {purchase_order_id} not found")
        
    qs = PurchaseOrderDetail.objects.filter(PurchaseOrderID=order)
    return [_serialize(d) for d in qs]

def get_vendor_order_detail(vendor_order_detail_id: int) -> dict:
    try:
        detail = VendorOrderDetail.objects.get(pk=vendor_order_detail_id)
        return _serialize(detail)
    except VendorOrderDetail.DoesNotExist:
        raise ValueError(f"VendorOrderDetail with id {vendor_order_detail_id} not found")

def list_vendor_order_details(vendor_order_id: int) -> list:
    qs = VendorOrderDetail.objects.filter(vendor_order_id=vendor_order_id)
    return [_serialize(d) for d in qs]

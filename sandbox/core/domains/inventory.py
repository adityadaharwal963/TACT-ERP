from datetime import datetime, date
from django.forms.models import model_to_dict
from core.models import Product, ProductCategory, StockMovement, Supplier
from core.models import StockMovementType

def _serialize(instance) -> dict:
    data = model_to_dict(instance)
    for field in instance._meta.fields:
        val = getattr(instance, field.name)
        if isinstance(val, (date, datetime)):
            data[field.name] = val.isoformat()
    return data

# ── Inventory ──────────────────────────────────────────────
# Models: Product, ProductCategory, StockMovement

def get_product(product_id: int) -> dict:
    try:
        product = Product.objects.get(pk=product_id)
        return _serialize(product)
    except Product.DoesNotExist:
        raise ValueError(f"Product with id {product_id} not found")

def list_products(category_id: int = None, supplier_id: int = None, below_quantity: int = None) -> list:
    qs = Product.objects.all()
    if category_id is not None:
        try:
            category = ProductCategory.objects.get(pk=category_id)
            qs = qs.filter(CategoryID=category)
        except ProductCategory.DoesNotExist:
            raise ValueError(f"ProductCategory with id {category_id} not found")
            
    if supplier_id is not None:
        try:
            supplier = Supplier.objects.get(pk=supplier_id)
            qs = qs.filter(SupplierID=supplier)
        except Supplier.DoesNotExist:
            raise ValueError(f"Supplier with id {supplier_id} not found")
            
    if below_quantity is not None:
        qs = qs.filter(Quantity__lt=below_quantity)
        
    return [_serialize(p) for p in qs]

def update_product(product_id: int, **fields) -> dict:
    ALLOWED = {'ProductName', 'SKU', 'CategoryID', 'SupplierID', 'Quantity', 'Price'}
    invalid = set(fields.keys()) - ALLOWED
    if invalid:
        raise ValueError(f"Invalid fields: {invalid}. Allowed: {ALLOWED}")

    try:
        product = Product.objects.get(pk=product_id)
    except Product.DoesNotExist:
        raise ValueError(f"Product with id {product_id} not found")

    if 'CategoryID' in fields:
        try:
            category = ProductCategory.objects.get(pk=fields['CategoryID'])
            fields['CategoryID'] = category
        except ProductCategory.DoesNotExist:
            raise ValueError(f"ProductCategory with id {fields['CategoryID']} not found")

    if 'SupplierID' in fields:
        try:
            supplier = Supplier.objects.get(pk=fields['SupplierID'])
            fields['SupplierID'] = supplier
        except Supplier.DoesNotExist:
            raise ValueError(f"Supplier with id {fields['SupplierID']} not found")

    for k, v in fields.items():
        setattr(product, k, v)
    product.save()
    return _serialize(product)

def get_product_category(category_id: int) -> dict:
    try:
        category = ProductCategory.objects.get(pk=category_id)
        return _serialize(category)
    except ProductCategory.DoesNotExist:
        raise ValueError(f"ProductCategory with id {category_id} not found")

def list_product_categories() -> list:
    qs = ProductCategory.objects.all()
    return [_serialize(c) for c in qs]

def create_stock_movement(product_id: int, quantity_change: int, movement_type: str, movement_date: str) -> dict:
    try:
        product = Product.objects.get(pk=product_id)
    except Product.DoesNotExist:
        raise ValueError(f"Product with id {product_id} not found")

    valid_types = [c[0] for c in StockMovementType.choices]
    if movement_type not in valid_types:
        raise ValueError(f"Invalid movement_type '{movement_type}'. Must be one of: {valid_types}")

    movement = StockMovement.objects.create(
        ProductID=product,
        QuantityChange=quantity_change,
        MovementType=movement_type,
        MovementDate=datetime.fromisoformat(movement_date+" 00:00:00+00:00")
    )
    return _serialize(movement)

def get_stock_movements(product_id: int = None, movement_type: str = None, date_from: str = None) -> list:
    qs = StockMovement.objects.all()
    if product_id is not None:
        try:
            product = Product.objects.get(pk=product_id)
            qs = qs.filter(ProductID=product)
        except Product.DoesNotExist:
            raise ValueError(f"Product with id {product_id} not found")
            
    if movement_type is not None:
        valid_types = [c[0] for c in StockMovementType.choices]
        if movement_type not in valid_types:
            raise ValueError(f"Invalid movement_type '{movement_type}'. Must be one of: {valid_types}")
        qs = qs.filter(MovementType=movement_type)
        
    if date_from is not None:
        qs = qs.filter(MovementDate__gte=date.fromisoformat(date_from))
        
    return [_serialize(m) for m in qs]

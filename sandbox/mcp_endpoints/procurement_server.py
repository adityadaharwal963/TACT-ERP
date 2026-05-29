import os
import django
import sys
from typing import Optional

# Setup Django environment
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'erp_project.settings')
django.setup()

from fastmcp import FastMCP
from core.domains import procurement

mcp = FastMCP("ERP-Procurement")

@mcp.tool()
def get_supplier(supplier_id: int) -> dict:
    """Fetch a single supplier record."""
    return procurement.get_supplier(supplier_id)

@mcp.tool()
def list_suppliers() -> list:
    """Fetch all supplier records."""
    return procurement.list_suppliers()

@mcp.tool()
def create_purchase_order(supplier_id: int, order_date: str) -> dict:
    """Create a new purchase order.
    ARGS date in YYYY-MM-DD string format
    """
    return procurement.create_purchase_order(supplier_id=supplier_id, order_date=order_date, status="DRAFT")

@mcp.tool()
def get_purchase_order(purchase_order_id: int) -> dict:
    """Fetch a single purchase order record."""
    return procurement.get_purchase_order(purchase_order_id)

@mcp.tool()
def list_purchase_orders(supplier_id: Optional[int] = None, status: Optional[str] = None) -> list:
    """Fetch multiple purchase order records with optional filters.
    status options : [RECEIVED,APPROVED,SUBMITTED,DRAFT]
    """
    if status is not None:
        status = status.upper()
    return procurement.list_purchase_orders(supplier_id=supplier_id, status=status)

@mcp.tool()
def update_purchase_order(purchase_order_id: int, supplier_id: Optional[int] = None, order_date: Optional[str] = None, status: Optional[str] = None) -> dict:
    """Update an existing purchase order.
    ARGS
    date in YYYY-MM-DD string format
    status options : [RECEIVED,APPROVED,SUBMITTED,DRAFT]
    """
    fields = {}
    if supplier_id is not None: fields['SupplierID'] = supplier_id
    if order_date is not None: fields['OrderDate'] = order_date
    if status is not None: fields['Status'] = status.upper()
    return procurement.update_purchase_order(purchase_order_id, **fields)

@mcp.tool()
def create_purchase_order_detail(purchase_order_id: int, product_id: int, quantity: int, unit_price: float, total: float) -> dict:
    """Create a new purchase order detail (line item)."""
    return procurement.create_purchase_order_detail(purchase_order_id=purchase_order_id, product_id=product_id, quantity=quantity, unit_price=unit_price, total=total)

@mcp.tool()
def get_purchase_order_details(purchase_order_id: int) -> list:
    """Fetch all details for a specific purchase order."""
    return procurement.get_purchase_order_details(purchase_order_id)

@mcp.tool()
def get_vendor_order_detail(vendor_order_detail_id: int) -> dict:
    """Fetches a single VendorOrderDetail record."""
    return procurement.get_vendor_order_detail(vendor_order_detail_id=vendor_order_detail_id)

@mcp.tool()
def list_vendor_order_details(vendor_order_id: int) -> list:
    """Lists all VendorOrderDetail records for a given vendor_order_id."""
    return procurement.list_vendor_order_details(vendor_order_id=vendor_order_id)

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0",port=9005)

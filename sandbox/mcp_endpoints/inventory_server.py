import os
import django
import sys
from typing import Optional

# Setup Django environment
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'erp_project.settings')
django.setup()

from fastmcp import FastMCP
from core.domains import inventory

mcp = FastMCP("ERP-Inventory")

@mcp.tool()
def get_product(product_id: int) -> dict:
    """Fetch a single product record."""
    return inventory.get_product(product_id)

@mcp.tool()
def list_products(category_id: Optional[int] = None, supplier_id: Optional[int] = None, below_quantity: Optional[int] = None) -> list:
    """Fetch multiple product records with optional filters."""
    return inventory.list_products(category_id=category_id, supplier_id=supplier_id, below_quantity=below_quantity)

@mcp.tool()
def update_product(product_id: int, product_name: Optional[str] = None, sku: Optional[str] = None, category_id: Optional[int] = None, supplier_id: Optional[int] = None, quantity: Optional[int] = None, price: Optional[float] = None) -> dict:
    """Update an existing product record."""
    fields = {}
    if product_name is not None: fields['ProductName'] = product_name
    if sku is not None: fields['SKU'] = sku
    if category_id is not None: fields['CategoryID'] = category_id
    if supplier_id is not None: fields['SupplierID'] = supplier_id
    if quantity is not None: fields['Quantity'] = quantity
    if price is not None: fields['Price'] = price
    return inventory.update_product(product_id, **fields)

@mcp.tool()
def get_product_category(category_id: int) -> dict:
    """Fetch a single product category record."""
    return inventory.get_product_category(category_id)

@mcp.tool()
def list_product_categories() -> list:
    """Fetch all product categories."""
    return inventory.list_product_categories()

@mcp.tool()
def create_stock_movement(product_id: int, quantity_change: int, movement_type: str, movement_date: str) -> dict:
    """Create a new stock movement record. ARGS date in YYYY-MM-DD string format"""
    return inventory.create_stock_movement(product_id=product_id, quantity_change=quantity_change, movement_type=movement_type, movement_date=movement_date)

@mcp.tool()
def get_stock_movements(product_id: Optional[int] = None, movement_type: Optional[str] = None, date_from: Optional[str] = None) -> list:
    """Fetch stock movements with optional filters. ARGS date in YYYY-MM-DD string format"""
    return inventory.get_stock_movements(product_id=product_id, movement_type=movement_type, date_from=date_from)

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0",port=9006)

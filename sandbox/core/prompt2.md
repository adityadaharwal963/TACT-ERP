# Prompt: Add Missing Tools to ERP Tool Library

## Context
You have already implemented a set of ERP tools in `tools.py`. The following tools are missing and must be added. Each tool must follow the exact same implementation standards as the existing tools:

- `models.py` is the source of truth — field names, FK relationships, and choice values must match exactly
- Return plain `dict` or `list` of dicts — never a model instance
- Raise `ValueError` for missing records or invalid choice values
- Accept date/datetime as ISO 8601 strings, parse inside the tool
- `update_*` tools must whitelist allowed fields
- Auto PKs are never accepted as input in `create_*` tools

---

## Missing Tools to Implement

### Finance

```python
def create_budget(department_id: int, fiscal_year: int, amount: float) -> dict:
    """
    Creates a Budget record.
    Maps to: Budget(department_id, fiscal_year, amount)
    No FK validation needed — department_id is a plain IntegerField.
    Returns: {budget_id, department_id, fiscal_year, amount}
    """

def get_expense(expense_id: int) -> dict:
    """
    Fetches a single Expense record by ExpenseID.
    Maps to: Expense(ExpenseID, ExpenseCategory, Amount, ExpenseDate, Description)
    Raises ValueError if not found.
    Returns: {expense_id, expense_category, amount, expense_date, description}
    """

def get_department_expense(expense_id: int) -> dict:
    """
    Fetches a single DepartmentExpense record by expense_id.
    Maps to: DepartmentExpense(expense_id, department_id, expense_date, amount, description)
    Raises ValueError if not found.
    Returns: {expense_id, department_id, expense_date, amount, description}
    """

def get_invoice_standard(invoice_id: int) -> dict:
    """
    Fetches a single InvoiceStandard record by invoice_id.
    Maps to: InvoiceStandard(invoice_id, order_id, invoice_date, due_date, total_amount)
    Note: order_id is a plain IntegerField, not a FK — no FK validation needed.
    Raises ValueError if not found.
    Returns: {invoice_id, order_id, invoice_date, due_date, total_amount}
    """

def list_invoice_items(invoice_id: int) -> list:
    """
    Lists all InvoiceItem records for a given InvoiceStandard.
    Maps to: InvoiceItem(invoice_item_id, invoice_id→InvoiceStandard, product_id→Product, quantity, price)
    Validate invoice_id exists in InvoiceStandard before querying.
    Returns: [{invoice_item_id, invoice_id, product_id, quantity, price}, ...]
    """
```

### Sales

```python
def get_sales_order_detail(order_detail_id: int) -> dict:
    """
    Fetches a single SalesOrderDetail record by OrderDetailID.
    Maps to: SalesOrderDetail(OrderDetailID, OrderID→SalesOrder, ProductID→Product, Quantity, UnitPrice, Total)
    Raises ValueError if not found.
    Returns: {order_detail_id, order_id, product_id, quantity, unit_price, total}
    """
```

### Procurement

```python
def get_vendor_order_detail(vendor_order_detail_id: int) -> dict:
    """
    Fetches a single VendorOrderDetail record by vendor_order_detail_id.
    Maps to: VendorOrderDetail(vendor_order_detail_id, vendor_order_id, product_id→Product, quantity, price)
    Note: vendor_order_id is a plain IntegerField, not a FK.
    Raises ValueError if not found.
    Returns: {vendor_order_detail_id, vendor_order_id, product_id, quantity, price}
    """

def list_vendor_order_details(vendor_order_id: int) -> list:
    """
    Lists all VendorOrderDetail records for a given vendor_order_id.
    Note: vendor_order_id is a plain IntegerField — no FK validation needed.
    Returns: [{vendor_order_detail_id, vendor_order_id, product_id, quantity, price}, ...]
    """
```

### Support

```python
def delete_support_ticket(ticket_id: int) -> dict:
    """
    Deletes a SupportTicket record by TicketID.
    Raises ValueError if ticket not found.
    Returns: {"deleted": True, "ticket_id": <ticket_id>}
    """
```

---

## Checklist Before Finalizing

- [ ] All field names match `models.py` exactly
- [ ] FK fields validated before use (`invoice_id → InvoiceStandard`, `product_id → Product`)
- [ ] Plain `IntegerField` references (e.g., `vendor_order_id`, `department_id`, `order_id` in InvoiceStandard) are NOT validated as FKs
- [ ] All returns are plain dicts with snake_case keys
- [ ] `create_budget` does not accept `budget_id` as input
- [ ] Date fields serialized as ISO strings in returned dicts

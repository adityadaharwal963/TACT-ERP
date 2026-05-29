import os
import glob
import json
import re

# We will generate core/serializers/domain.py and core/api/domain.py

os.makedirs('core/api', exist_ok=True)
os.makedirs('core/serializers', exist_ok=True)

# Generate a base serializers.py that just imports all models and creates generic serializers
models_list = [
    "ProjectStatus", "TaskStatus", "LeadStatus", "SupportTicketStatus", 
    "SalesOrderStatus", "InvoiceStatus", "PaymentMethod", "PurchaseOrderStatus", 
    "StockMovementType", "Employee", "Project", "UserRole", "UserPermission", 
    "Payroll", "Task", "Expense", "ExpenseReport", "DepartmentExpense", 
    "InvoiceStandard", "InvoiceItem", "Customer", "Lead", "VendorOrderDetail", 
    "Budget", "SupportTicket", "User", "AuditLog", "SystemReport", 
    "SalesOrder", "SalesOrderDetail", "InvoiceMain", "Payment", 
    "PurchaseOrder", "PurchaseOrderDetail", "ProductCategory", 
    "Supplier", "Product", "StockMovement"
]

with open('core/serializers/base.py', 'w') as f:
    f.write("from rest_framework import serializers\n")
    f.write("from core.models import *\n\n")
    for m in models_list:
        if not m.endswith('Status') and not m.endswith('Type') and m not in ['PaymentMethod']:
            f.write(f"class {m}Serializer(serializers.ModelSerializer):\n")
            f.write(f"    class Meta:\n")
            f.write(f"        model = {m}\n")
            f.write(f"        fields = '__all__'\n\n")


url_patterns = []

for file in glob.glob("*.md"):
    if file in ["Database Schema.md", "domains.md", "README.md", "implementation_plan.md", "task.md"]: continue
    if file.startswith("api"): continue # ignore generic api files if they exist

    domain_name = file.replace('.md', '')
    
    with open(file, "r") as f:
        content = f.read()

    blocks = re.finditer(r"```json\n([\s\S]*?)\n```", content)
    
    tools = []
    for match in blocks:
        try:
            data = json.loads(match.group(1))
            if "name" in data:
                tools.append(data)
        except:
            pass

    if not tools:
        continue

    # Generate serializers
    with open(f"core/serializers/{domain_name}.py", 'w') as f:
        f.write("from rest_framework import serializers\n")
        f.write("from core.serializers.base import *\n\n")

    # Generate views
    with open(f"core/api/{domain_name}.py", 'w') as f:
        f.write("from rest_framework.decorators import api_view\n")
        f.write("from rest_framework.response import Response\n")
        f.write("from core.models import *\n")
        f.write(f"from core.serializers.{domain_name} import *\n\n")

        for tool in tools:
            func_name = tool['name']
            f.write(f"@api_view(['GET', 'POST'])\n")
            f.write(f"def {func_name}(request):\n")
            f.write(f"    \"\"\"{tool.get('description', '')}\"\"\"\n")
            f.write(f"    # Extract parameters\n")
            f.write(f"    data = request.data if request.method == 'POST' else request.query_params\n")
            
            props = tool.get('inputSchema', {}).get('properties', {})
            for p, pinfo in props.items():
                default = pinfo.get('default')
                if default is not None:
                    if isinstance(default, str):
                        f.write(f"    {p} = data.get('{p}', '{default}')\n")
                    else:
                        f.write(f"    {p} = data.get('{p}', {default})\n")
                else:
                    f.write(f"    {p} = data.get('{p}')\n")
            
            f.write(f"    \n    # TODO: Implement {func_name} logic here\n")
            f.write(f"    return Response({{'message': '{func_name} executed successfully', 'data': {{}}}})\n\n")

            url_patterns.append((domain_name, func_name))

# Generate urls.py
with open("core/urls.py", "w") as f:
    f.write("from django.urls import path\n")
    # import views
    domains = set([u[0] for u in url_patterns])
    for d in domains:
        f.write(f"from core.api import {d}\n")
    
    f.write("\nurlpatterns = [\n")
    for d, func in url_patterns:
        f.write(f"    path('api/{d}/{func}/', {d}.{func}, name='{func}'),\n")
    f.write("]\n")

print("Generated code successfully.")

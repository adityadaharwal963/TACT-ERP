from django.core.management.base import BaseCommand
from core.models import (
    Employee, Project, UserRole, UserPermission, Payroll, Task,
    Expense, ExpenseReport, DepartmentExpense, InvoiceStandard, InvoiceItem,
    Customer, Lead, VendorOrderDetail, Budget, SupportTicket, User,
    AuditLog, SystemReport, SalesOrder, SalesOrderDetail, InvoiceMain,
    Payment, PurchaseOrder, PurchaseOrderDetail, ProductCategory, Supplier,
    Product, StockMovement
)
import os

class Command(BaseCommand):
    help = 'Fetches data for all models from the database and writes it to a .txt file'

    def add_arguments(self, parser):
        # Allow the user to specify an output file name optionally
        parser.add_argument(
            '--output',
            type=str,
            default='database_export.txt',
            help='Specify the output txt file name (default: database_export.txt)'
        )

    def handle(self, *args, **kwargs):
        output_file = kwargs['output']
        self.stdout.write(self.style.WARNING(f'Fetching data from the database...'))

        # List of all models to export
        models_to_export = [
            UserRole, UserPermission, User, Employee, Project, Task, Payroll,
            Expense, ExpenseReport, DepartmentExpense, Budget, 
            ProductCategory, Supplier, Product, StockMovement,
            Customer, Lead, SupportTicket,
            SalesOrder, SalesOrderDetail, PurchaseOrder, PurchaseOrderDetail,
            VendorOrderDetail, InvoiceStandard, InvoiceItem, InvoiceMain, 
            Payment, SystemReport, AuditLog
        ]

        try:
            # Open the file in write mode with utf-8 encoding
            with open(output_file, 'w', encoding='utf-8') as file:
                file.write("Full Database Export Data\n")
                
                total_records = 0

                # Iterate through each model
                for model in models_to_export:
                    queryset = model.objects.all()
                    count = queryset.count()
                    total_records += count

                    # Write model header
                    file.write(f"\n\n{'=' * 100}\n")
                    file.write(f"MODEL: {model.__name__} (Total Records: {count})\n")
                    file.write(f"{'=' * 100}\n")

                    if not count:
                        file.write("No data found for this model.\n")
                        continue

                    # Iterate through the queryset and dynamically write fields to the text file
                    for obj in queryset:
                        field_data = []
                        for field in model._meta.fields:
                            # Get string representation of each field's value
                            value = getattr(obj, field.name)
                            field_data.append(f"{field.name}: {value}")
                        
                        file.write(" | ".join(field_data) + "\n")

            self.stdout.write(self.style.SUCCESS(f'Successfully exported {total_records} records across {len(models_to_export)} models to {output_file}'))
            
        except IOError as e:
            self.stdout.write(self.style.ERROR(f'An error occurred while writing to the file: {e}'))
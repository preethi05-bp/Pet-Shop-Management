from django.contrib import admin
from django.http import HttpResponse
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib import colors
from .models import Order, OrderItem

# Inline for Order Items inside Order view
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1
    readonly_fields = ('get_cost',)
    fields = ('product', 'price', 'quantity', 'get_cost')

    def get_cost(self, obj):
        return obj.get_cost()
    get_cost.short_description = 'Total Cost'

# Customizing Order Admin
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('user', 'created', 'status', 'get_total_price')
    list_filter = ('status', 'created')
    search_fields = ('user__username', 'user__email')
    inlines = [OrderItemInline]
    actions = ['download_pdf']

    def get_total_price(self, obj):
        return obj.get_total_price
    get_total_price.short_description = 'Total Price'

    def download_pdf(self, request, queryset):
        # Create a PDF response
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename="orders_report.pdf"'

        # Initialize PDF
        pdf = SimpleDocTemplate(response, pagesize=A4)
        styles = getSampleStyleSheet()
        elements = [Paragraph('Orders Report', styles['Title']), Spacer(1, 12)]

        # Table header
        data = [['User', 'Created', 'Status', 'Total Price']]
        
        # Add each order to the table
        for order in queryset:
           # Check the correct user attribute (use email if username isn't available)
            data.append([
    order.user.email if hasattr(order.user, 'email') else 'N/A',
    order.created.strftime('%Y-%m-%d'),
    order.status,
    f"${order.get_total_price():,.2f}" if callable(order.get_total_price) else order.get_total_price

])

        # Style the table
        table = Table(data)
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ]))

        elements.append(table)
        pdf.build(elements)

        return response

    download_pdf.short_description = 'Download PDF Report'

# Register OrderItem independently
@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('order', 'product', 'price', 'quantity', 'get_cost')
    search_fields = ('product__name',)

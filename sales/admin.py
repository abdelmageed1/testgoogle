from django.contrib import admin
from .models import Customer, SaleOrder, SaleOrderItem

class SaleOrderItemInline(admin.TabularInline):
    model = SaleOrderItem
    extra = 1

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone')
    search_fields = ('name', 'email', 'phone')

@admin.register(SaleOrder)
class SaleOrderAdmin(admin.ModelAdmin):
    list_display = ('order_number', 'customer', 'date_order', 'status')
    list_filter = ('status', 'date_order')
    search_fields = ('order_number', 'customer__name')
    inlines = [SaleOrderItemInline]

@admin.register(SaleOrderItem)
class SaleOrderItemAdmin(admin.ModelAdmin):
    list_display = ('order', 'product', 'quantity', 'unit_price')

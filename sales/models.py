from django.db import models
from inventory.models import Product

class Customer(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

class SaleOrder(models.Model):
    ORDER_STATUS = (
        ('DRAFT', 'Draft'),
        ('CONFIRMED', 'Confirmed'),
        ('DONE', 'Done'),
        ('CANCELLED', 'Cancelled'),
    )

    order_number = models.CharField(max_length=50, unique=True)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='sale_orders')
    date_order = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=ORDER_STATUS, default='DRAFT')

    def __str__(self):
        return f"{self.order_number} - {self.customer.name}"

class SaleOrderItem(models.Model):
    order = models.ForeignKey(SaleOrder, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.DecimalField(max_digits=10, decimal_places=2, default=1.0)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.quantity} x {self.product.name} on {self.order.order_number}"

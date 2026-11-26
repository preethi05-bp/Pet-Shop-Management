from django.db.models.signals import pre_delete
from django.dispatch import receiver
from .models import OrderItem

@receiver(pre_delete, sender=OrderItem)
def restore_stock(sender, instance, **kwargs):
    instance.product.stock_quantity += instance.quantity
    instance.product.save()

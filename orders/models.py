from django.db import models
from django.conf import settings
from places.models import Table, Place, Shift
from menu.models import Dish


class Order(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'Pending'
        IN_PROGRESS = 'in_progress', 'In Progress'
        READY = 'ready', 'Ready'
        SERVED = 'served', 'Served'
        CLOSED = 'closed', 'Closed'
        CANCELED = 'canceled', 'Canceled'

    shift = models.ForeignKey(Shift, on_delete=models.PROTECT, related_name='orders')
    waiter = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='orders')
    table = models.ForeignKey(Table, on_delete=models.CASCADE, related_name='orders')
    place = models.ForeignKey(Place, on_delete=models.CASCADE, related_name='orders')
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['table'],
                condition=models.Q(status__in=['pending', 'in_progress', 'ready', 'served']),
                name='unique_active_order_per_table'
            )
        ]

    def calculate_total_price(self):
        total = sum(item.total() for item in self.items.all())
        self.total_price = total
        self.save()

    def close_order(self):
        self.status = self.Status.CLOSED
        self.save()

        self.table.is_busy = False
        self.table.save()

    def __str__(self):
        return f"Order #{self.id} (Table {self.table.number})"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    dish = models.ForeignKey(Dish, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def total(self):
        return self.dish.price * self.quantity

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.order.calculate_total_price()

    def __str__(self):
        return f"{self.dish.name} x{self.quantity}"

from io import BytesIO
import qrcode

from django.contrib.auth.models import User
from django.db import models
from django.core.files import File
from django.conf import settings
from django.utils import timezone

from orders.models import Order


# Create your models here.


class Place(models.Model):
    name = models.CharField(max_length=100, verbose_name='Name of your place')
    code = models.CharField(max_length=10, verbose_name='Code of your place')
    owner = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Owner')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class Table(models.Model):
    place = models.ForeignKey(Place, on_delete=models.CASCADE, related_name='tables')
    number = models.PositiveIntegerField(verbose_name='Number of your table')
    qr_code = models.ImageField(upload_to='qrcodes', null=True, blank=True)
    is_busy = models.BooleanField(default=False, verbose_name='Is busy')

    def __str__(self):
        return f'Table{self.number}'

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if not self.qr_code:
            qr_data = f"https://easyorder.com/menu/{self.place.id}/table/{self.id}/"
            qr_img = qrcode.make(qr_data)
            buffer = BytesIO()
            qr_img.save(buffer, format='PNG')
            filename = f"table_{self.id}_qr.png"
            self.qr_code.save(filename, File(buffer), save=False)
            super().save(update_fields=['qr_code'])


class Shift(models.Model):
    place = models.ForeignKey(
        Place,
        on_delete=models.CASCADE,
        related_name='shifts',
        verbose_name="Place"
    )
    senior_waiter = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='opened_shifts',
        verbose_name="Senior waiter"
    )
    opened_at = models.DateTimeField(auto_now_add=True, verbose_name="Opened at")
    closed_at = models.DateTimeField(blank=True, null=True, verbose_name="Closed at")
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name="Total")
    is_open = models.BooleanField(default=True, verbose_name="Is Open")

    def close_shift(self):
        closed_orders = self.place.orders.filter(
            status=Order.Status.CLOSED,
            created_at__gte=self.opened_at,
            created_at__lte=timezone.now()
        )
        self.total_amount = sum(o.total_price for o in closed_orders)
        self.end_time = timezone.now()
        self.save()

    def __str__(self):
        return f"Shift in {self.place.name} ({'is open' if self.is_open else 'closed'})"
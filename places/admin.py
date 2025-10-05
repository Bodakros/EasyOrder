from django.contrib import admin
from .models import Place, Table, Shift


@admin.register(Place)
class PlaceAdmin(admin.ModelAdmin):
    list_display = ('name', 'owner', 'created_at')
    search_fields = ('name', 'owner__username')
    list_filter = ('created_at',)
    ordering = ('-created_at',)


@admin.register(Table)
class TableAdmin(admin.ModelAdmin):
    list_display = ('place', 'number', 'is_busy', 'qr_preview')
    list_filter = ('place', 'is_busy')
    search_fields = ('number',)

    def qr_preview(self, obj):
        if obj.qr_code:
            return f'<img src="{obj.qr_code.url}" width="50" height="50" />'
        return "—"
    qr_preview.allow_tags = True
    qr_preview.short_description = "QR"


@admin.register(Shift)
class ShiftAdmin(admin.ModelAdmin):
    list_display = ('place', 'senior_waiter', 'opened_at', 'closed_at', 'total_amount', 'is_open')
    list_filter = ('place', 'is_open')
    search_fields = ('place__name', 'senior_waiter__username')
    ordering = ('-opened_at',)

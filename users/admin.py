from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'role', 'phone_number', 'is_senior_waiter', 'daily_code')
    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ('role', 'phone_number', 'is_senior_waiter', 'daily_code', 'code_generated_at')}),
    )

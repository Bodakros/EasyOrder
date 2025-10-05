from django.contrib import admin
from .models import Menu, Category, SubCategory, Dish


class SubCategoryInline(admin.TabularInline):
    model = SubCategory
    extra = 1


class CategoryInline(admin.TabularInline):
    model = Category
    extra = 1


@admin.register(Menu)
class MenuAdmin(admin.ModelAdmin):
    list_display = ('name', 'place')
    inlines = [CategoryInline]


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'menu')
    inlines = [SubCategoryInline]


@admin.register(SubCategory)
class SubCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'category')


@admin.register(Dish)
class DishAdmin(admin.ModelAdmin):
    list_display = ('name', 'subcategory', 'category', 'price', 'available')

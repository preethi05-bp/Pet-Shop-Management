from django.contrib import admin

from .models import Category, Product

admin.site.register(Category)
from django.contrib import admin
from .models import Product
from django.contrib import admin
from django.utils.html import format_html
from django.urls import path
from django.shortcuts import render
from django.contrib.admin.sites import site

from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'stock_quantity', 'date_created', 'low_stock_warning')
    prepopulated_fields = {'slug': ('title',)}

    def low_stock_warning(self, obj):
        if obj.stock_quantity < 10:
            return format_html(
                '<span style="color: red; font-weight: bold;">Low Stock!</span>'
            )
        return "Sufficient Stock"

    low_stock_warning.short_description = "Stock Status"

    class Media:
        js = ('js/stock_alert.js',)

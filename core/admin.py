from django.contrib import admin
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("code", "name", "owner")  # hiển thị các cột
    search_fields = ("code", "name")          # cho phép tìm kiếm
    list_filter = ("owner",)                  # lọc theo user

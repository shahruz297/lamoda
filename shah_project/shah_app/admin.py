from django.contrib import admin
from . models import *
from . models import Product, Cart, CartItem


# Register your models here.
admin.site.register(Category)
admin.site.register(Product)
admin.site.register(Banner)
admin.site.register(right_banner)
admin.site.register(Right_banner2)

admin.site.register(The_Banner2)
admin.site.register(The_Mini_right_banner)
admin.site.register(The_Mini_right_banner2)
admin.site.register(Population)
admin.site.register(Aktual)
admin.site.register(Promotion)
admin.site.register(BannerRow)

admin.site.register(Cart)
admin.site.register(CartItem)

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    can_delete = False
    extra = 0
    fields = ['product', 'quantity']

    def product_price(self, obj):
        return obj.product.price

    product_price.short_description = 'Цена за единицу'


@admin.register(Order)

class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'phone', 'total_price', 'created_at']
    search_fields = ['name', 'phone']
    inlines = [OrderItemInline]
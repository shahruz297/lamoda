from . import views
from django.urls import path

urlpatterns = [
    path('', views.home, name='home'),
    path('categ/<int:id>', views.get_products, name='cat_detail'),
    path('det/<int:id>', views.get_item, name='item'),
    path('register/', views.registerPage, name='register'),
    path('login/', views.login_page, name='login'),
    path('log_out/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),



    # Страница корзины
    path('cart/', views.cart_detail, name='cart_detail'),
    path('cart2/', views.cart_detail2, name='cart_detail2'),

    # Добавление товара в корзину
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'), # Здесь проверяем наличие
    
    # Увеличение количества позиции в корзине + 
    path('cart/increase/<int:item_id>/', views.increase_quantity, name='increase_quantity'),
    
    # Уменьшение количества позиции в корзине -
    path('cart/decrease/<int:item_id>/', views.decrease_quantity, name='decrease_quantity'),
    
    # Удаление позиции из корзины х
    path('cart/remove/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),



    path('checkout/', views.checkout, name='checkout'),
    path('order-success/', views.order_success, name='order_success')

]
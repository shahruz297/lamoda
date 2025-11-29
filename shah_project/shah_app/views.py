from django.shortcuts import render,redirect    
from . models import *  
from .forms import ProductForm
from django.contrib.auth.decorators import login_required   
from .forms import CreateUserForm
from django.contrib.auth.models import auth
from django.contrib.auth import authenticate, login,logout
from .forms import LoginForm

from django.shortcuts import get_object_or_404     
from django.contrib.auth.decorators import login_required
from .models import *
from django.db.models import Q

from .forms import OrderForm



 

# Create your views here.
def home(request):
    categorys = Category.objects.all()
    banners = Banner.objects.all()
    minibanners = right_banner.objects.all()
    banner2 = Right_banner2.objects.all()

    banners2 = The_Banner2.objects.all()
    right_banners = The_Mini_right_banner.objects.all()
    right_banner2 = The_Mini_right_banner2.objects.all()
    popul = Product.objects.filter(popular=True)

    population_page = Population.objects.all()
    

    aktual_page = Aktual.objects.all()
    promo = Promotion.objects.all()
    bannerend = BannerRow.objects.all()


    # search box

    search = request.GET.get('q')
    if search:
        products = Product.objects.filter(
            Q(name__icontains=search) |
            Q(price__icontains=search)
        )
        return render(request, 'search.html', {'products':products})
    else :
        products = Product.objects.all()





    # продукт косады
    
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            form = ProductForm()
            redirect('home')
    else:
        form = ProductForm()
    return render(request, 'index.html', {'categorys' : categorys, 'form' : form, 'banners' : banners, 'minibanners' : minibanners, 'banner2' : banner2, 'banners2': banners2 , 'right_banners' : right_banners , 'right_banner2' : right_banner2 , 'population_page': population_page, 'aktual_page' : aktual_page, 'promo':promo, 'bannerend' : bannerend, 'popul':popul, 'products': products})







def get_products(request, id):
    products = Product.objects.filter(category_id=id)
    category2 = Category.objects.all()
    return render(request, 'products.html', {'products' : products, 'category2':category2})

def get_item(request, id):
    product = Product.objects.get(id=id)
    endproducts = Product.objects.get(id=id)
    category2 = Category.objects.all()
    return render(request, 'products2.html', {'product' : product, 'endproducts': endproducts, 'category2':category2})



def registerPage(request):
    form = CreateUserForm()
    if request.method == 'POST':
        form = CreateUserForm(request.POST)
        if form.is_valid(): 
            form.save()
            return redirect('home')
    context = {'form' : form}
    return render(request, 'register.html', context)


def login_page(request):

    form = LoginForm(request, data = request.POST)

    if form.is_valid():
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request,username=username, password=password)

        if user is not None:
            auth.login(request,user)
            return redirect('home')
    context = {'form':form}

    return render(request, 'login.html', context=context)

def logout_view(request):
    logout( )
    return redirect('login')

@login_required(login_url='login')
def dashboard(request):
    return render(request, 'dashboard.html')









# корзина коды

# --- Өнімді себетке қосу үшін арналған View ---
@login_required
def add_to_cart(request, product_id):
    # 1. Получаем продукт или возвращаем 404, если не найден
    product = get_object_or_404(Product, id=product_id)

    # 2. Получаем или создаем корзину для текущего пользователя
    cart, created = Cart.objects.get_or_create(user=request.user)

    # 3. Получаем или создаем позицию в корзине (CartItem) для этого продукта
    cart_item, item_created = CartItem.objects.get_or_create(
        cart=cart, 
        product=product
    )

    # 4. Если позиция уже существовала, увеличиваем количество
    if not item_created:
        cart_item.quantity += 1
        cart_item.save()

    # 5. Перенаправляем пользователя на страницу с деталями корзины
    return redirect('cart_detail')


@login_required
def cart_detail(request):
    # Получаем корзину или создаем новую, если нет
    cart = Cart.objects.filter(user=request.user).first()
    if not cart:
        cart = Cart.objects.create(user=request.user)

    # Вычисляем общую стоимость
    total_price = sum(item.get_total_price() for item in cart.items.all())

    # Отображаем содержимое корзины
    return render(request, 'cart_detail.html', {'cart': cart, 'total_price': total_price})


@login_required
def cart_detail2(request):
    # Получаем корзину или создаем новую, если нет
    cart = Cart.objects.filter(user=request.user).first()
    if not cart:
        cart = Cart.objects.create(user=request.user)

    # Вычисляем общую стоимость
    total_price = sum(item.get_total_price() for item in cart.items.all())

    # Отображаем содержимое корзины
    return render(request, 'cart_detail3.html', {'cart': cart, 'total_price': total_price})





# --- View для увеличения количества товара ++ ---
@login_required
def increase_quantity(request, item_id):
    # Получаем позицию корзины (CartItem) или возвращаем 404
    cart_item = get_object_or_404(CartItem, id=item_id)
    
    # Увеличиваем количество
    cart_item.quantity += 1
    cart_item.save()

    return redirect('cart_detail2')

# --- View для уменьшения количества товара --,  ---
@login_required
def decrease_quantity(request, item_id):
    # Получаем позицию корзины (CartItem)
    cart_item = get_object_or_404(CartItem, id=item_id)
    
    # Проверяем, что количество больше 1
    if cart_item.quantity > 1:
        # Уменьшаем количество на 1 и сохраняем
        cart_item.quantity -= 1
        cart_item.save()
    else:
        # Если количество равно 1, и мы хотим его уменьшить, удаляем позицию
        cart_item.delete()

    return redirect('cart_detail2')


@login_required
def remove_from_cart(request, item_id):
    # Находим позицию корзины (CartItem) по ID или возвращаем 404   х
    cart_item = get_object_or_404(CartItem, id=item_id)
    
    # Удаляем позицию из базы данных
    cart_item.delete()
    
    # Перенаправляем пользователя на страницу с деталями корзины
    return redirect('cart_detail2')









@login_required
def checkout(request):
    cart = get_object_or_404(Cart, user=request.user)
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user
            order.total_price = sum(item.get_total_price() for item in cart.items.all())
            order.save()


            for item in cart.items.all():
                OrderItem.objects.create(
                    order = order,
                    product=item.product,
                    quantity=item.quantity
                )
            cart.items.all().delete()
            return redirect('order_success')
    else:
        form = OrderForm()
    return render(request, 'checkout.html', {'form':form, 'cart':cart})

def order_success(request):
    return render(request, 'order_success.html')
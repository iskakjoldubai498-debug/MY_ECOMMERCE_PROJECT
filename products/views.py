from django.shortcuts import render, get_object_or_404
from .models import Category, Product

# 1. Башкы бет (Premium Home)
def home_view(request):
    categories = Category.objects.all()
    # Эң жаңы келген 6 товарды гана чыгарабыз
    products = Product.objects.all().order_by('-id')[:6]
    
    context = {
        'categories': categories,
        'products': products
    }
    return render(request, 'home.html', context)

# 2. Каталог (Фильтрация менен)
def catalog_view(request):
    category_id = request.GET.get('category')
    categories = Category.objects.all()
    
    if category_id:
        products = Product.objects.filter(category_id=category_id)
    else:
        products = Product.objects.all()

    context = {
        'categories': categories,
        'products': products,
    }
    return render(request, 'catalog.html', context)

# 3. Товардын толук барагы
def product_detail_view(request, pk):
    # pk аркылуу товарды табабыз, жок болсо 404 чыгарат
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'product_detail.html', {'product': product})

# 4. Корзина
def cart_view(request):
    return render(request, 'cart.html')
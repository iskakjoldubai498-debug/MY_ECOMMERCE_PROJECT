from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
# Бардык керектүү функцияларды импорттойбуз
from products.views import home_view, catalog_view, product_detail_view, cart_view 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_view, name='home'),             # Башкы бет (Premium Home)
    path('catalog/', catalog_view, name='catalog'), # Каталог (Фильтрация менен)
    path('product/<int:pk>/', product_detail_view, name='product_detail'), # Товардын барагы
    path('cart/', cart_view, name='cart'),       # Корзина
]

# Сүрөттөр (Media) серверде туура көрүнүшү үчүн
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

# 1. 'add_product' функциясын импортко кошуңуз
from products.views import (
    home, 
    product_detail, 
    signup_view, 
    login_view, 
    logout_view, 
    profile_view,
    add_product  # <-- МУНУ КОШУҢУЗ
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('product/<int:pk>/', product_detail, name='product_detail'),
    path('profile/', profile_view, name='profile'),
    
    # 2. Жаңы жарыя кошуу үчүн жолду кошуңуз
    path('add/', add_product, name='add_product'), # <-- МУНУ КОШУҢУЗ

    path('signup/', signup_view, name='signup'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
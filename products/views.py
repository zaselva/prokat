from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .models import Product, Category
from .forms import SignUpForm, ProductForm
from bookings.forms import BookingForm
from bookings.models import Booking

# 1. БАШКЫ БЕТ
def home(request):
    category_id = request.GET.get('category')
    if category_id:
        products = Product.objects.filter(category_id=category_id, is_available=True)
    else:
        products = Product.objects.filter(is_available=True)
    
    categories = Category.objects.all()
    return render(request, 'index.html', {
        'products': products, 
        'categories': categories
    })

# 2. ТОВАРДЫН ЖЕКЕ БЕТИ ЖАНА БРОНДОО
def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    
    if request.method == 'POST':
        if not request.user.is_authenticated:
            return redirect('login')
            
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.product = product
            booking.user = request.user
            booking.save()
            return redirect('profile')
    else:
        form = BookingForm()

    return render(request, 'product_detail.html', {
        'product': product,
        'form': form
    })

# 3. ЖАҢЫ ЖАРЫЯ КОШУУ (Сендеги 'vendor' талаасына ылайыкталды)
@login_required
def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            # КАТАНЫ ОҢДОО: 'owner' ордуна базаңдагы 'vendor' колдонулду
            product.vendor = request.user 
            product.save()
            return redirect('profile')
    else:
        form = ProductForm()
    
    return render(request, 'product_form.html', {'form': form})

# 4. ЛИЧНЫЙ КАБИНЕТ (ПРОФИЛЬ)
@login_required
def profile_view(request):
    # КАТАНЫ ОҢДОО: Бул жерде да 'vendor' колдонулду
    my_products = Product.objects.filter(vendor=request.user).order_by('-id')
    
    my_bookings = Booking.objects.filter(user=request.user).order_by('-id')
    
    return render(request, 'profile.html', {
        'user_products': my_products,
        'bookings': my_bookings
    })

# 5. КАТТАЛУУ, КИРҮҮ ЖАНА ЧЫГУУ
def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = SignUpForm()
    return render(request, 'signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('home')
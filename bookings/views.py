from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Booking
from .forms import BookingForm
from django.contrib.auth.decorators import login_required

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.product = product
            booking.user = request.user  # Брондогон адам
            booking.save()
            return redirect('profile') # Брондогондон кийин профилине жиберебиз
    else:
        form = BookingForm()

    return render(request, 'product_detail.html', {
        'product': product,
        'form': form
    })
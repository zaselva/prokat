from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Product # Product моделин импорттоо маанилүү!

# 1. КАТТАЛУУ ФОРМАСЫ (SIGNUP)
class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email']

# 2. ТОВАР КОШУУ ФОРМАСЫ (Бул жок болгондуктан ката берип жаткан)
class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        # Базадагы кайсы талаалар формада көрүнүшү керек:
        fields = ['title', 'description', 'price', 'category', 'image']
        
        # Дизайнды сулуу кылуу үчүн Tailwind стилдерин кошобуз:
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'w-full p-4 rounded-2xl bg-gray-50 border-none text-sm font-bold focus:ring-2 focus:ring-blue-100 outline-none',
                'placeholder': 'Товардын аты...'
            }),
            'description': forms.Textarea(attrs={
                'class': 'w-full p-4 rounded-2xl bg-gray-50 border-none text-sm font-medium focus:ring-2 focus:ring-blue-100 outline-none',
                'placeholder': 'Товар жөнүндө кенен маалымат...',
                'rows': 4
            }),
            'price': forms.NumberInput(attrs={
                'class': 'w-full p-4 rounded-2xl bg-gray-50 border-none text-sm font-bold focus:ring-2 focus:ring-blue-100 outline-none',
                'placeholder': 'Баасы (сом)'
            }),
            'category': forms.Select(attrs={
                'class': 'w-full p-4 rounded-2xl bg-gray-50 border-none text-sm font-bold focus:ring-2 focus:ring-blue-100 outline-none'
            }),
            'image': forms.FileInput(attrs={
                'class': 'w-full text-xs text-gray-400 file:mr-4 file:py-2 file:px-4 file:rounded-full file:border-0 file:text-[10px] file:font-black file:uppercase file:bg-blue-50 file:text-blue-600 hover:file:bg-blue-100'
            }),
        }
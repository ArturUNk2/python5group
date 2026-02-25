from django.shortcuts import render

# Create your views here.

def product(request):
    return render(request, 'product.html')

def next_to_page(request):
    return render(request, 'next_page.html')

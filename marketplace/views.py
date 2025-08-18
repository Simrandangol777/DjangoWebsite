from django.shortcuts import render
from django.http import HttpResponse
from products.models import Category, Product
from blog.models import Category, Blog


def home(request):
    products = Product.objects.all().filter(status=True)
    blogs = Blog.objects.all()[:3]

    context = {
        'products': products,
    }

    return render(request, 'home/home.html', {'products': products, 'blogs': blogs})
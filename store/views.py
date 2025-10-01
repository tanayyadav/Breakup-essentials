from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .models import Product, CartItem


def signup_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password1 = request.POST['password1']
        password2 = request.POST['password2']

        if password1 != password2:
            messages.error(request, "Passwords do not match")
            return redirect('signup')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('signup')

        user = User.objects.create_user(
            username=username, email=email, password=password1)
        user.save()
        return redirect('signin')

    return render(request, 'store/signup.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('index')
        else:
            messages.error(request, "Invalid login credentials")
            return redirect('signin')

    return render(request, 'store/signin.html')


def logout_view(request):
    logout(request)
    return redirect('signin')


@login_required(login_url='signin')
def index(request):
    return render(request, 'store/index.html')


@login_required(login_url='signin')
def breakupessentials(request):
    products = Product.objects.all()
    return render(request, 'store/breakupessentials.html', {'products': products})


@login_required(login_url='signin')
def contact(request):
    return render(request, 'store/contact.html')


@login_required(login_url='signin')
def cart(request):
    cart_items = CartItem.objects.filter(user=request.user)
    total = sum(item.product.price * item.quantity for item in cart_items)
    return render(request, 'store/cart.html', {'cart_items': cart_items, 'total': total})


@login_required(login_url='signin')
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart_item, created = CartItem.objects.get_or_create(
        user=request.user, product=product)
    if not created:
        cart_item.quantity += 1
    cart_item.save()
    return JsonResponse({'status': 'ok', 'quantity': cart_item.quantity})


@login_required(login_url='signin')
def update_cart_item(request, product_id, action):
    product = get_object_or_404(Product, id=product_id)

    try:
        cart_item = CartItem.objects.get(user=request.user, product=product)
    except CartItem.DoesNotExist:
        return JsonResponse({'status': 'not_found'})

    if action == 'increase':
        cart_item.quantity += 1
    elif action == 'decrease':
        cart_item.quantity -= 1
        if cart_item.quantity <= 0:
            cart_item.delete()
            return JsonResponse({'status': 'deleted'})

    cart_item.save()
    return JsonResponse({'status': 'updated', 'quantity': cart_item.quantity})


@login_required(login_url='signin')
def thankyou(request):
    CartItem.objects.filter(user=request.user).delete()
    return render(request, 'store/thankyou.html')

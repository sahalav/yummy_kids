from django.shortcuts import render, redirect, get_object_or_404
from .models import Cart, CartItem
from meals.models import Meal
from django.contrib.auth.decorators import login_required

def get_user_cart(user):
    if not user.is_authenticated:
        return None
    cart, created = Cart.objects.get_or_create(user=user)
    return cart

@login_required
def add_to_cart(request, meal_id):
    meal = get_object_or_404(Meal, id=meal_id)
    cart = get_user_cart(request.user)
    item, created = CartItem.objects.get_or_create(cart=cart, meal=meal)
    if not created:
        item.quantity += 1
        item.save()
    return redirect("cart_detail")

@login_required
def cart_detail(request):
    cart = get_user_cart(request.user)
    return render(request, "cart/cart_detail.html", {"cart": cart})
def update_cart_item(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)
    if request.method == "POST":
        quantity = int(request.POST.get('quantity', 1))
        if quantity > 0:
            item.quantity = quantity
            item.save()
        else:
            item.delete()  # remove if 0
    return redirect('cart_detail')

@login_required
def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)
    item.delete()
    return redirect("cart_detail")

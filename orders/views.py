from django.shortcuts import render, redirect, get_object_or_404
from cart.models import Cart
from .models import Order, OrderItem
from django.contrib.auth.decorators import login_required
from django.contrib import messages

@login_required
def checkout_view(request):
    cart = Cart.objects.get(user=request.user)

    if request.method == "POST":
        order = Order.objects.create(
            user=request.user,
            full_name=request.POST.get("full_name"),
            email=request.POST.get("email"),
            address=request.POST.get("address"),
            phone=request.POST.get("phone"),
            total_price=cart.total_price()
        )

        for item in cart.items.all():
            OrderItem.objects.create(
                order=order,
                meal=item.meal,
                quantity=item.quantity
            )

        cart.items.all().delete()
        return redirect('order_success', order_id=order.id)

    return render(request, 'orders/checkout.html', {'cart': cart})

@login_required
def order_success_view(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, 'orders/order_success.html', {'order': order})
def my_orders_view(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'orders/my_orders.html', {'orders': orders})
@login_required
def cancel_order_view(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    if order.status == 'Pending':
        order.status = 'Cancelled'
        order.save()
        messages.success(request, f"Order #{order.id} has been cancelled.")
    else:
        messages.warning(request, "You can only cancel pending orders.")
    return redirect('my_orders')
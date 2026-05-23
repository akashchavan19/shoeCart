from django.shortcuts import render

# Create your views here.
from django.views import View
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.mixins import LoginRequiredMixin
from cart.models import Address, CartItem
from .models import Order, OrderItem
from django.utils import timezone

class SelectAddressView(LoginRequiredMixin, View):
    def get(self, request):
        addresses = Address.objects.filter(user=request.user)
        return render(request, 'orders/select_address.html', {'addresses': addresses})

    def post(self, request):
        address_id = request.POST.get('address_id')
        address = get_object_or_404(Address, id=address_id, user=request.user)

        # Create order
        order = Order.objects.create(user=request.user, address=address, placed_at=timezone.now())

        # Add cart items to order
        session_key = request.session.session_key
        cart_items = CartItem.objects.filter(session_key=session_key)
        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                shoe=item.shoe,
                quantity=item.quantity,
                size=None  # Add size later if you're storing it
            )

        # Clear cart
        cart_items.delete()

        return redirect('order-success')


from django.shortcuts import render

def order_success(request):
    return render(request, 'orders/order_success.html')


from cart.models import Address

from django.contrib.auth.decorators import login_required

@login_required
def checkout_redirect(request):
    has_address = Address.objects.filter(user=request.user).exists()
    if has_address:
        return redirect('select-address')
    else:
        return redirect('add-address')
    
from django.views.generic import TemplateView

class OrderSuccessView(TemplateView):
    template_name = 'orders/order_success.html'


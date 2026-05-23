from django.shortcuts import render
from django.views import View
from django.shortcuts import get_object_or_404, redirect
from .models import CartItem
from products.models import Shoe
from django.views.generic import ListView
from django.views.generic.edit import CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Address
from .forms import AddressForm

class AddToCartView(View):
    def get(self, request, shoe_id):
        shoe = get_object_or_404(Shoe, id=shoe_id)
        session_key = get_session_key(request)

        cart_item, created = CartItem.objects.get_or_create(
            shoe=shoe,
            session_key=session_key
        )

        if not created:
            cart_item.quantity += 1
            cart_item.save()

        return redirect('view-cart')


# Create your views here.
# cart/views.py

def get_session_key(request):
    if not request.session.session_key:
        request.session.create()
    return request.session.session_key



class CartListView(ListView):
    model = CartItem
    template_name = 'cart/cart.html'
    context_object_name = 'cart_items'

    def get_queryset(self):
        session_key = get_session_key(self.request)
        return CartItem.objects.filter(session_key=session_key)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        cart_items = context['cart_items']
        context['total'] = sum(item.shoe.price * item.quantity for item in cart_items)
        return context

class RemoveFromCartView(View):
    def get(self, request, item_id):
        item = get_object_or_404(CartItem, id=item_id)
        item.delete()
        return redirect('view-cart')


class AddAddressView(LoginRequiredMixin, CreateView):
    model = Address
    form_class = AddressForm
    template_name = 'cart/add_address.html'
    success_url = reverse_lazy('select-address')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)
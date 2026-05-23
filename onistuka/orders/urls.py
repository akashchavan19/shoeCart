from django.urls import path
from .views import SelectAddressView, order_success
from .views import checkout_redirect
from .views import OrderSuccessView
urlpatterns = [
    path('select-address/', SelectAddressView.as_view(), name='select-address'),
    path('order-success/', order_success, name='order-success'),
    path('checkout/', checkout_redirect, name='checkout'),
     path('order-success/', OrderSuccessView.as_view(), name='order-success'),
]
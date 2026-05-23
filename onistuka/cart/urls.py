from django.urls import path
from .views import AddToCartView, CartListView, RemoveFromCartView
from .views import AddAddressView
urlpatterns=[
    path('add/<int:shoe_id>/', AddToCartView.as_view(), name='add-to-cart'),
    path('', CartListView.as_view(), name='view-cart'),
    path('remove/<int:item_id>/', RemoveFromCartView.as_view(), name='remove-from-cart'),
    path('add-address/', AddAddressView.as_view(), name='add-address'),
]
from django.urls import path
from .views import HomeView, ShoeListView, ShoeDetailView, MenShoeListView
from .views import WomenShoeListView
from . import views
from .views import ShoeSearchView


urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('shoes/', ShoeListView.as_view(), name='shoe-list'),
    path('shoes/<int:pk>/', views.ShoeDetailView.as_view(), name='shoe-detail'),
    path('men/', MenShoeListView.as_view(), name='men-shoes'),
     path('women/', WomenShoeListView.as_view(), name='women-shoes'),
     path('search/', ShoeSearchView.as_view(), name='shoe-search'),
]

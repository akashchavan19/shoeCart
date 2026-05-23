from django.shortcuts import render
from django.views.generic import TemplateView, ListView
from django.views.generic.detail import DetailView
from .models import Shoe
# Create your views here.
class HomeView(TemplateView):
    template_name = 'home.html'

class ShoeListView(ListView):
    model = Shoe
    template_name = 'onistuka/products/shoe_list.html'
    context_object_name = 'shoes'

class ShoeDetailView(DetailView):
    model = Shoe
    template_name = 'products/shoe_detail.html'
    context_object_name = 'shoe'

class MenShoeListView(ListView):
    model = Shoe
    template_name = 'products/men_products.html'
    context_object_name = 'shoes'

    def get_queryset(self):
        return Shoe.objects.filter(category='Men')

class WomenShoeListView(ListView):
    model = Shoe
    template_name = 'products/women_shoes.html'  # 👈 create this template
    context_object_name = 'shoes'

    def get_queryset(self):
        return Shoe.objects.filter(category='Women')
    
from django.views.generic import ListView
from .models import Shoe

class ShoeSearchView(ListView):
    model = Shoe
    template_name = 'products/shoe_search_results.html'
    context_object_name = 'shoes'

    def get_queryset(self):
        query = self.request.GET.get('q')
        return Shoe.objects.filter(name__icontains=query) if query else Shoe.objects.none()


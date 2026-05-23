from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from .views import RegisterView
from django.urls import reverse_lazy


class LogoutViewGETAllowed(LogoutView):
    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)


urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
     path('login/', LoginView.as_view(
        template_name='accounts/login.html',
        redirect_authenticated_user=True,
        success_url = reverse_lazy('home')  # ✅ ensure redirect works
    ), name='login'),
    path('logout/', LogoutView.as_view(next_page='home'), name='logout'),
]

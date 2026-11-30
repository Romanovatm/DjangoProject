from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView

from users.forms import UserLoginForm
from users.views import CreateUserView

app_name = 'users'

urlpatterns = [
        path('login/', LoginView.as_view(template_name='users/login.html', authentication_form=UserLoginForm), name='login'),
        path('logout/', LogoutView.as_view(next_page='users:login'), name='logout'),
        path('register/', CreateUserView.as_view(), name='register'),
]

from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.core.mail import send_mail

from django.conf import settings
from users.forms import UserRegisterForm, UserLoginForm
from users.models import User


class CreateUserView(CreateView):
    model = User
    form_class = UserRegisterForm
    template_name = "users/user_form.html"
    success_url = reverse_lazy('users:login')

    def form_valid(self, form):
        response = super().form_valid(form)
        send_mail(
            subject='Добро пожаловать в наш сервис!',
            message='Спасибо за регистрацию на нашем сайте. Ваш аккаунт успешно создан.',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[self.object.email],
            fail_silently=False,
        )
        return response


class UserLoginView(LoginView):
    form_class = UserLoginForm
    success_url = reverse_lazy('catalog:home')

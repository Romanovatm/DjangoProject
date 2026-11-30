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
    success_url = reverse_lazy('users:login')

    def form_valid(self, form):
        user: User = form.save()
        self.send_welcome_email(user.email)
        return super().form_valid(form)

    @staticmethod
    def send_welcome_email(user_email):
        subject = 'Добро пожаловать в наш сервис!'
        message = 'Спасибо за регистрацию на нашем сайте. Ваш аккаунт успешно создан.'
        from_email = settings.DEFAULT_FROM_EMAIL
        recipient_list = [user_email]
        send_mail(subject, message, from_email, recipient_list)

class UserLoginView(LoginView):
    form_class = UserLoginForm
    success_url = reverse_lazy('catalog:home')

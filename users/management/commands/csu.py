import os

from django.core.management import BaseCommand, CommandError

from django.contrib.auth import get_user_model


class Command(BaseCommand):
    help = 'Создаёт суперпользователя из переменных окружения'

    def handle(self, *args, **options):
        email = os.getenv('DJANGO_SUPERUSER_EMAIL')
        password = os.getenv('DJANGO_SUPERUSER_PASSWORD')
        if not email or not password:
            raise CommandError(
                'Задайте DJANGO_SUPERUSER_EMAIL и '
                'DJANGO_SUPERUSER_PASSWORD'
            )

        User = get_user_model()
        if User.objects.filter(email=email).exists():
            self.stdout.write(self.style.WARNING(f'Суперпользователь {email} уже существует'))
            return

        user = User.objects.create(
            email=email,
            is_staff=True,
            is_superuser=True,
            is_active=True,
        )
        user.set_password(password)
        user.save()
        self.stdout.write(self.style.SUCCESS('Суперпользователь создан'))

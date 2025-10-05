from django.contrib.auth.backends import ModelBackend
from .models import User


class FlexibleLoginBackend(ModelBackend):

    def authenticate(self, request, username=None, password=None, **kwargs):
        if not username or not password:
            return None

        try:
            user = User.objects.get(username=username)
        except User.DoesNotExist:
            try:
                user = User.objects.get(phone_number=username)
            except User.DoesNotExist:
                return None

        if user.username == username and user.check_password(password) and user.role == User.Roles.OWNER:
            return user

        if user.username == username and user.daily_code == password and user.role == User.Roles.OWNER:
            return user

        if user.phone_number == username and user.check_password(password):
            return user

        if user.phone_number == username and user.daily_code == password:
            return user

        return None

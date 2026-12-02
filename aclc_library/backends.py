from django.contrib.auth.backends import ModelBackend
from django.contrib.auth import get_user_model
from django.db.models import Q

class EmailOrUsernameBackend(ModelBackend):
 def authenticate(self, request, username=None, password=None, **kwargs):
# Get the user model.
     user_model = get_user_model()

     # If no username is provided, try to authenticate using the email address.
     if username is None:
         username = kwargs.get(user_model.USERNAME_FIELD)

     # Query for users that match the username or email address.
     users = user_model._default_manager.filter(
         Q(**{user_model.USERNAME_FIELD: username}) | Q(email__iexact=username)
     )

     # If no users are found, return None.
     if not users:
         return None

     # Iterate through the users and check if any of them have the provided password.
     for user in users:
         if user.check_password(password):
             return user

     # If no user has the provided password, return None.
     return None
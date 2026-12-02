from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import views
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required, user_passes_test, permission_required
from django.views.generic.edit import UpdateView
from django.views.generic import ListView
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy

from django.contrib import messages

from django.contrib.auth.models import User
from .models import Profile
# Create your views here.
from django import forms
from django.template.loader import render_to_string

from .forms import ProfileForm, CustomUserCreationForm

from library.models import Loan, Reservation

	
class EditProfileView(UpdateView, LoginRequiredMixin):
	model = Profile
	success_url = "/accounts/profile"
	template_name = "accounts/edit.html"
	form_class = ProfileForm

	def form_valid(self, form):
		messages.success(self.request, "Profile updated successfully!")
		return super().form_valid(form)
	
	def get_object(self):
		return self.request.user.profile

class EditUserView(UpdateView, LoginRequiredMixin):
	model = User
	success_url = "/accounts/"
	template_name = "accounts/edit.html"
	fields =  ['username', 'first_name', 'last_name', 'email']

	def form_valid(self, form):
		messages.success(self.request, "Profile updated successfully!")
		return super().form_valid(form)
	
	def get_object(self):
		return self.request.user
	
	def get_form(self, form_class=None):
		form = super().get_form(form_class)
		form.fields['username'].widget.attrs['readonly'] = 'readonly'
		form.fields['first_name'].widget.attrs['readonly'] = 'readonly'
		form.fields['last_name'].widget.attrs['readonly'] = 'readonly'
		form.fields['email'].help_text = "NOTE: This is where we send updates related to your account, make sure you set the correct email address!"
		return form

class PasswordChangeDoneView(views.PasswordChangeDoneView, LoginRequiredMixin):
	success_url = "accounts/profile/"
	template_name = "accounts/profile.html"	

class LoginView(views.LoginView):
	redirect_authenticated_user = True

	def form_valid(self, form):
		messages.success(self.request, "Welcome back % s! Thanks for logging in."  % form.get_user().first_name )
		return super().form_valid(form)
	
	def get_success_url(self) -> str:
		return reverse_lazy('accounts:user_profile', kwargs={'username': self.request.user.username})

class UserManagementView(ListView):
	model = User
	template_name = 'accounts/user_management.html'
	context_object_name = 'users'

class PasswordChangeView(views.PasswordChangeView, LoginRequiredMixin):
	template_name = "accounts/edit.html"

	def form_valid(self, form):
		messages.success(self.request, "Password changed successfully!")
		return super().form_valid(form)
	
#create class-based view of user_profile
class UserProfileView(View):
	def get(self, request, username):
		user = get_object_or_404(User, username=username)

		context = {
			'user': user,
			'loans': Loan.objects.filter(loaner=user),
			'reservations': Reservation.objects.filter(user=user),

		}
		return render(request, 'accounts/user_profile.html', context)



# class FollowUserView(View, LoginRequiredMixin):
# 	def post(self, request, username):
# 		verb = 'followed'
# 		user_to_follow = get_object_or_404(User, username=username)
# 		request.user.social.following.add(user_to_follow)
# 		user_to_follow.social.followers.add(request.user)


# 		messages.success(request, "You are now following %s" % user_to_follow.username)

# 		# Create a new notification for the user
# 		message = f"{request.user.username} has followed you."
# 		notify.send(
# 			sender=request.user,
# 			recipient=user_to_follow,
# 			verb=verb,
# 			target=user_to_follow,
# 			description=message
# 		)

# 		return redirect('accounts:user_profile', username=username)
	
# class UnfollowUserView(View, LoginRequiredMixin):
# 	def post(self, request, username):
# 		user_to_unfollow = get_object_or_404(User, username=username)
# 		request.user.social.following.remove(user_to_unfollow)
# 		user_to_unfollow.social.followers.remove(request.user)

# 		messages.success(request, "You are no longer following %s" % user_to_unfollow.username)

# 		return redirect('accounts:user_profile', username=username)
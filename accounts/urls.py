from django.urls import path
from django.contrib.auth import views as auth_views

from . import views

app_name = 'accounts'
urlpatterns = [
    path('profile/', views.EditProfileView.as_view(), name='edit_profile'),
    path('', views.EditUserView.as_view(), name='edit_user'),
    path('management/', views.UserManagementView.as_view(), name='user_management'),
    path('login/', views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('password_change/', views.PasswordChangeView.as_view(), name='password_change'),
    path('password_change/done/', auth_views.PasswordChangeDoneView.as_view(), name='password_change_done'),
    path('password_reset/', auth_views.PasswordResetView.as_view(), name='password_reset'),
    path('password_reset/done/', auth_views.PasswordResetDoneView.as_view(), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(), name='password_reset_confirm'),
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(), name='password_reset_complete'),
    path('<str:username>/', views.UserProfileView.as_view(), name='user_profile'),



    # path('register/', views.register, name='register'),
    # path('activate/<uidb64>/<token>/', views.activate, name='activate'),
    # path('register/complete/', views.registration_complete, name='registration_complete'),

   
]

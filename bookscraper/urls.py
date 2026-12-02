from django.urls import path

from . import views

app_name = 'bookscraper'
urlpatterns = [
    path('add_book', views.add_book, name='add_book'),
    path('video_feed/', views.video_feed, name='video_feed'),
    path('confirm', views.ConfirmView.as_view(), name='confirm'),
]

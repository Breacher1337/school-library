from django.shortcuts import render

from django.contrib.auth import views
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required, user_passes_test, permission_required
from django.views.generic.edit import UpdateView, CreateView
from django.views.generic import ListView


from library.models import Book, Category
# Create your views here.

class HomeView(ListView):
    model = Book
    template_name = 'management/home.html'
    context_object_name = 'books'
    paginate_by = 10

    def get_queryset(self):
        return Book.objects.all().order_by('title')

    def get_context_data(self, **kwargs):
        context = super(HomeView, self).get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        return context
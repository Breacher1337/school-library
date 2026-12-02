
from django.forms import ModelForm
from django import forms
from datetime import timedelta, date
from django_select2 import forms as s2forms


from .models import Book, Author, Publisher, Category



class BookForm(forms.ModelForm):
    authors = forms.CharField(max_length=100)

    class Meta:
        model = Book
        fields = ['title', 'description', 'authors']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['authors'].widget.attrs.update({
            'data-provide': 'typeahead',
            'autocomplete': 'off',
        })

class AuthorForm(ModelForm):
    class Meta:
        model = Author
        fields = '__all__'
        exclude = ['slug', 'date_added', 'date_updated', 'added_by', 'updated_by']

class PublisherForm(ModelForm):
    class Meta:
        model = Publisher
        fields = '__all__'
        exclude = ['slug', 'date_added', 'date_updated', 'added_by', 'updated_by']

class CategoryForm(ModelForm):
    class Meta:
        model = Category
        fields = '__all__'
        exclude = ['slug', 'date_added', 'date_updated', 'added_by', 'updated_by']






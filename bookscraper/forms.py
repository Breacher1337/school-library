from django import forms


from library.models import Book

class BookForm(forms.ModelForm):
    author_name = forms.CharField(max_length=100)
    publisher_name = forms.CharField(max_length=100)
    category_name = forms.CharField(max_length=100)
    thumbnail = forms.CharField(max_length=500)

    class Meta:
        model = Book
        fields = ['title', 'isbn', 'author_name', 'publisher_name', 'category_name', 'published_date', 'total_copies', 'available_copies', 'description', 'thumbnail']

    def __init__(self, *args, **kwargs):
        super(BookForm, self).__init__(*args, **kwargs)
        self.fields['author_name'].widget.attrs['readonly'] = True
        self.fields['publisher_name'].widget.attrs['readonly'] = True
        self.fields['category_name'].widget.attrs['readonly'] = True
        self.fields['description'].widget.attrs['class'] = 'materialize-textarea'
        self.fields['description'].widget.attrs['style'] = "padding:12px; border-bottom: 0; border: black 1px solid;"


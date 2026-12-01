from django import forms

from .models import Book


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ["title", "author", "status"]


class BookStatusForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ["status"]

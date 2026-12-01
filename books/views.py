from django.http import HttpResponseBadRequest
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods, require_POST

from .forms import BookForm, BookStatusForm
from .models import Book


def book_list(request):
    return render(
        request,
        "books/book_list.html",
        {"books": Book.objects.all(), "statuses": Book.Status.choices},
    )


@require_http_methods(["GET", "POST"])
def book_create(request):
    form = BookForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("books:list")
    return render(
        request,
        "books/book_form.html",
        {"form": form, "page_title": "Add a book"},
    )


@require_http_methods(["GET", "POST"])
def book_edit(request, pk):
    book = get_object_or_404(Book, pk=pk)
    form = BookForm(request.POST or None, instance=book)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("books:list")
    return render(
        request,
        "books/book_form.html",
        {"form": form, "page_title": "Edit book", "book": book},
    )


@require_POST
def book_status(request, pk):
    book = get_object_or_404(Book, pk=pk)
    form = BookStatusForm(request.POST, instance=book)
    if not form.is_valid():
        return HttpResponseBadRequest("Choose a valid reading status.")
    form.save()
    return redirect("books:list")


@require_http_methods(["GET", "POST"])
def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        book.delete()
        return redirect("books:list")
    return render(request, "books/book_confirm_delete.html", {"book": book})

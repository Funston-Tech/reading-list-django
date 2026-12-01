from django.urls import path

from . import views

app_name = "books"

urlpatterns = [
    path("", views.book_list, name="list"),
    path("books/add/", views.book_create, name="create"),
    path("books/<int:pk>/edit/", views.book_edit, name="edit"),
    path("books/<int:pk>/status/", views.book_status, name="status"),
    path("books/<int:pk>/delete/", views.book_delete, name="delete"),
]

from django.test import TestCase
from django.urls import reverse

from .models import Book


class ReadingListTests(TestCase):
    def test_first_migration_adds_three_starter_books(self):
        self.assertEqual(Book.objects.count(), 3)
        self.assertCountEqual(
            Book.objects.values_list("title", "author", "status"),
            [
                ("The Clockwork Orchard", "Mara Ellison", Book.Status.TO_READ),
                ("Letters from a Floating City", "Jonah Wren", Book.Status.READING),
                ("A Field Guide to Quiet Places", "Nadia Rowe", Book.Status.FINISHED),
            ],
        )

    def test_list_displays_books(self):
        response = self.client.get(reverse("books:list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "The Clockwork Orchard")
        self.assertContains(response, "Mara Ellison")
        self.assertContains(response, '<li class="book-card">', count=3)

    def test_add_a_book(self):
        response = self.client.post(
            reverse("books:create"),
            {"title": "The Paper Compass", "author": "Alex North", "status": "to-read"},
        )

        self.assertRedirects(response, reverse("books:list"))
        self.assertTrue(
            Book.objects.filter(title="The Paper Compass", author="Alex North").exists()
        )

    def test_add_rejects_missing_details(self):
        response = self.client.post(
            reverse("books:create"),
            {"title": "", "author": "", "status": "to-read"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertFormError(response.context["form"], "title", "This field is required.")
        self.assertFormError(response.context["form"], "author", "This field is required.")
        self.assertEqual(Book.objects.count(), 3)

    def test_edit_a_book(self):
        book = Book.objects.create(title="Old title", author="Old author")
        response = self.client.post(
            reverse("books:edit", args=[book.pk]),
            {"title": "New title", "author": "New author", "status": "finished"},
        )

        self.assertRedirects(response, reverse("books:list"))
        book.refresh_from_db()
        self.assertEqual(book.title, "New title")
        self.assertEqual(book.author, "New author")
        self.assertEqual(book.status, Book.Status.FINISHED)

    def test_change_status_from_the_list(self):
        book = Book.objects.create(title="A book", author="An author")
        response = self.client.post(
            reverse("books:status", args=[book.pk]),
            {"status": "reading"},
        )

        self.assertRedirects(response, reverse("books:list"))
        book.refresh_from_db()
        self.assertEqual(book.status, Book.Status.READING)

    def test_change_status_rejects_an_unknown_value(self):
        book = Book.objects.create(title="A book", author="An author")
        response = self.client.post(
            reverse("books:status", args=[book.pk]),
            {"status": "abandoned"},
        )

        self.assertEqual(response.status_code, 400)
        book.refresh_from_db()
        self.assertEqual(book.status, Book.Status.TO_READ)

    def test_remove_a_book_after_confirmation(self):
        book = Book.objects.create(title="Remove me", author="An author")
        confirmation = self.client.get(reverse("books:delete", args=[book.pk]))
        self.assertContains(confirmation, "Remove me")

        response = self.client.post(reverse("books:delete", args=[book.pk]))

        self.assertRedirects(response, reverse("books:list"))
        self.assertFalse(Book.objects.filter(pk=book.pk).exists())

    def test_status_changes_require_post(self):
        book = Book.objects.create(title="A book", author="An author")
        response = self.client.get(reverse("books:status", args=[book.pk]))
        self.assertEqual(response.status_code, 405)

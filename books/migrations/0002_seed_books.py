from django.db import migrations


STARTER_BOOKS = [
    ("The Clockwork Orchard", "Mara Ellison", "to-read"),
    ("Letters from a Floating City", "Jonah Wren", "reading"),
    ("A Field Guide to Quiet Places", "Nadia Rowe", "finished"),
]


def add_starter_books(apps, schema_editor):
    Book = apps.get_model("books", "Book")
    Book.objects.bulk_create(
        [Book(title=title, author=author, status=status) for title, author, status in STARTER_BOOKS]
    )


class Migration(migrations.Migration):
    dependencies = [("books", "0001_initial")]

    operations = [
        migrations.RunPython(add_starter_books, migrations.RunPython.noop),
    ]

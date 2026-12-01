from django.db import models


class Book(models.Model):
    class Status(models.TextChoices):
        TO_READ = "to-read", "To read"
        READING = "reading", "Reading"
        FINISHED = "finished", "Finished"

    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.TO_READ,
    )

    class Meta:
        ordering = ["title", "author", "id"]

    def __str__(self):
        return f"{self.title} by {self.author}"

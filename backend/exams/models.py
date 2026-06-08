from django.db import models


class Exam(models.Model):

    TERM_CHOICES = [
        (1, "Term 1"),
        (2, "Term 2"),
        (3, "Term 3")
    ]

    name = models.CharField(
        max_length=100
    )

    term = models.IntegerField(
        choices=TERM_CHOICES
    )

    year = models.IntegerField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.name} {self.year}"
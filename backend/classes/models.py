from django.db import models
from subjects.models import Subject

class ClassStream(models.Model):
    FORM_CHOICES = [
        (1, "Form 1"),
        (2, "Form 2"),
        (3, "Form 3"),
        (4, "Form 4"),
    ]

    form_level = models.IntegerField(choices=FORM_CHOICES)
    stream_name = models.CharField(max_length=10)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('form_level', 'stream_name')

    def __str__(self):
        return f"Form {self.form_level}{self.stream_name}"


class ClassSubject(models.Model):

    class_stream = models.ForeignKey(
        ClassStream,
        on_delete=models.CASCADE
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE
    )

    class Meta:
        unique_together = (
            'class_stream',
            'subject'
        )

    def __str__(self):
        return f"{self.class_stream} - {self.subject}"
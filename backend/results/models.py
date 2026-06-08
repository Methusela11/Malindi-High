from django.db import models

from students.models import Student
from subjects.models import Subject
from exams.models import Exam


class Score(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE
    )

    exam = models.ForeignKey(
        Exam,
        on_delete=models.CASCADE
    )

    marks = models.DecimalField(
        max_digits=5,
        decimal_places=2
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        unique_together = (
            'student',
            'subject',
            'exam'
        )

    def __str__(self):
        return f"{self.student} - {self.subject}"
    

class GradeScale(models.Model):

    grade = models.CharField(max_length=2)

    min_mark = models.DecimalField(
        max_digits=5,
        decimal_places=2
    )

    max_mark = models.DecimalField(
        max_digits=5,
        decimal_places=2
    )

    remarks = models.CharField(
        max_length=100
    )

    def __str__(self):
        return self.grade
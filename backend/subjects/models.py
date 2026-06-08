from django.db import models

class Subject(models.Model):
    code = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['code']
    
    def __str__(self):
        return f"{self.code} - {self.name}"

class ClassSubject(models.Model):
    class_stream = models.ForeignKey('classes.ClassStream', on_delete=models.CASCADE, related_name='subjects')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='classes')
    teacher_name = models.CharField(max_length=200, blank=True)
    
    class Meta:
        unique_together = ('class_stream', 'subject')
    
    def __str__(self):
        return f"{self.class_stream} - {self.subject}"
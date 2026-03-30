from django.db import models
from django_quill.fields import QuillField
from django.contrib.auth.models import User
# Create your models here.
class BlogModel(models.Model):
    subject = models.CharField(max_length=200)
    content = QuillField()
    author = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.subject

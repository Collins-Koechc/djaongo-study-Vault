from django.db import models
from django.contrib.auth.models import User


class Tag(models.Model):

    name = models.CharField(max_length=50, unique=True)
    def __str__(self):
        return self.name

class Note(models.Model):
    title = models.CharField(max_length=120)
    content = models.TextField()
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    tags = models.ManyToManyField('Tag', blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
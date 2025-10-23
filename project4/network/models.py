from django.contrib.auth.models import AbstractUser
from django.views.generic import ListView
from django.db import models


class User(AbstractUser):
    follows = models.ManyToManyField('self', symmetrical=False, blank=True, related_name='following')

class Post(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="AuthorPost")
    content = models.TextField()
    likedby = models.ManyToManyField(User, related_name="likedby")
    creation_time = models.DateTimeField(auto_now_add=True)


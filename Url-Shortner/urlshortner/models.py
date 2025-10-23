from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class User(AbstractUser):
    email = models.EmailField(blank=True, null=True)

class Route(models.Model):
    name = models.CharField(max_length=24)
    link = models.CharField(max_length=2048)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)



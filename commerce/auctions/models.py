from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    pass

class Catego(models.Model):
    name = models.CharField(max_length=200, primary_key=True)

class Bids(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="authorbid")
    price = models.PositiveIntegerField()



class Auction(models.Model):
    name = models.CharField(max_length=200)
    description = models.CharField(max_length=400)
    auther = models.ForeignKey(User, on_delete=models.CASCADE, related_name="authorauction")
    imageUrl = models.CharField(max_length=1000, null=True, blank=True)
    category = models.ForeignKey(Catego, on_delete=models.CASCADE, related_name="catego", null=True, blank=True)
    watched_by = models.ManyToManyField(User, null=True, related_name="watched")
    top_bid = models.ForeignKey(Bids, on_delete=models.CASCADE, related_name="Bid", null=True, blank=True)
    is_active = models.BooleanField(default=True)
    

class Comments(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="authorcomment")
    content = models.CharField(max_length=400)
    auction = models.ForeignKey(Auction, on_delete=models.CASCADE, related_name="auciton")
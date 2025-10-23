from django.contrib import admin
from .models import Catego, Auction, Comments, Bids

# Register your models here.
admin.site.register([Catego, Auction, Comments, Bids])

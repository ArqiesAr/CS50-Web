from django.contrib.auth import authenticate, login, logout
from django.db import IntegrityError
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse

from .models import *


def login_view(request):
    if request.method == "POST":

        # Attempt to sign user in
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)

        # Check if authentication successful
        if user is not None:
            login(request, user)
            return HttpResponseRedirect(reverse("index"))
        else:
            return render(request, "auctions/login.html", {
                "message": "Invalid username and/or password."
            })
    else:
        return render(request, "auctions/login.html")


def logout_view(request):
    logout(request)
    return HttpResponseRedirect(reverse("index"))


def register(request):
    if request.method == "POST":
        username = request.POST["username"]
        email = request.POST["email"]

        # Ensure password matches confirmation
        password = request.POST["password"]
        confirmation = request.POST["confirmation"]
        if password != confirmation:
            return render(request, "auctions/register.html", {
                "message": "Passwords must match."
            })

        # Attempt to create new user
        try:
            user = User.objects.create_user(username, email, password)
            user.save()
        except IntegrityError:
            return render(request, "auctions/register.html", {
                "message": "Username already taken."
            })
        login(request, user)
        return HttpResponseRedirect(reverse("index"))
    else:
        return render(request, "auctions/register.html")



def newlisting(request):
    category_list = list(Catego.objects.values_list("name", flat=True))
    if request.method == "POST":
        bid = Bids(author=request.user, price=request.POST["startbid"])
        bid.save()
        if request.POST["category"] != "None":
            category = Catego.objects.get(name=request.POST["category"])
        else:
            category = None
            
        auuction = Auction(
            name=request.POST["title"],
            description=request.POST["description"],
            imageUrl=request.POST["url"],
            category=category, 
            auther=request.user,
            top_bid=bid
        )
        auuction.save()
        auuction.watched_by.add(request.user)
        auuction.save()


    return render(request, "auctions/newlisting.html", {
        "catego": category_list,
    })


def categories(request):
    category_list = list(Catego.objects.values_list("name", flat=True))

    return render(request, "auctions/categories.html",{
        "catego": category_list,
    })

def linkcategory(request, category):
    category_list = Catego.objects.get(name=f"{category}")
    auctions = list(Auction.objects.filter(category=category_list))

    return render(request, "auctions/index.html", {
        "Category": f"in Category: {category}",
        "auctions": auctions
    })

def index(request):
    auctions = list(Auction.objects.filter(is_active=True))
    return render(request, "auctions/index.html", {
        "Category": "",
        "auctions": auctions
    })

def listing(request, listingid):
    listing = Auction.objects.get(id=listingid)
    comments = Comments.objects.filter(auction=listing)
    varHTML = ""
    if request.method == "POST":
        if request.POST.get("newbid"):
            listing.top_bid = Bids(author=request.user, price=request.POST["newbid"])
            listing.top_bid.save()
            listing.save()

        elif request.POST.get("comment"):            
            Comments(author=request.user, content=request.POST["comment"], auction=listing).save()

        elif request.POST.get("close"):
            listing.is_active = False
            listing.save()
        
        elif request.POST.get("watchlist"):
            listing.watched_by.add(request.user)
            listing.save()

    if request.user == listing.auther and listing.is_active == True:
        varHTML = "close-btn"
    elif request.user == listing.top_bid.author and listing.is_active == False:
        varHTML = "bid-won"    
    if request.user.is_authenticated:
        if request.user != listing.auther and listing.is_active == True and not listing.watched_by.contains(request.user):
            varHTML = "watchlist"

    return render(request, "auctions/listing.html", {
        "item": listing,
        "comments": comments,
        "varHTML": varHTML
    })

def watchlist(request):
    auctions = list(Auction.objects.filter(watched_by=request.user))
    
    return render(request, "auctions/index.html", {
        "Category": f"that are watched by you.",
        "auctions": auctions
    })
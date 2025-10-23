from django.contrib.auth import authenticate, login, logout
from django.db import IntegrityError
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse
from django.core.paginator import Paginator
from .models import *
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required

def posts_page(PostsList, page_number,request):
    paginator = Paginator(PostsList, 10)
    return paginator.get_page(page_number)


def index(request):
    postnumber = request.GET.get("page")
    PostsList = Post.objects.all().order_by('-creation_time')
    posts = posts_page(PostsList, postnumber, request)

    return render(request, "network/index.html", {
        'posts': posts,
        'user': request.user
    })

def following(request):
    postnumber = request.GET.get("page")
    followed_users = request.user.follows.all()
    PostsList = Post.objects.filter(author__in=followed_users).order_by('-creation_time')
    posts = posts_page(PostsList, postnumber, request)

    return render(request, "network/index.html", {
        'posts': posts,
        'user': request.user
    })
    

def userprofile(request, username):
    requser = User.objects.get(username=username)
    postnumber = request.GET.get("page")
    PostsList = Post.objects.filter(author = requser).order_by('-creation_time')
    posts = posts_page(PostsList, postnumber, request)

    return render(request, "network/user.html", {
        "requser": requser,
        "selfuser": request.user,
        "posts": posts
    })


@login_required
def like_post(request, postid):
    post = Post.objects.get(id=postid)
    if post.likedby.filter(id=request.user.id).exists():
        post.likedby.remove(request.user)
    else:
        post.likedby.add(request.user)
    
    return JsonResponse({
        "likes": post.likedby.count() 
        })
    

@login_required
def new_post(request):
    if request.method == "POST":
        posttext = request.POST["posttext"] 
        Post(content=posttext, author=request.user).save()
    
    return HttpResponseRedirect(reverse("index"))


@login_required
def edit_post(request, postid):
    post = Post.objects.get(id=postid)
    if request.method == "POST" and request.user == post.author:
        post.content = request.POST["posttext"]
        post.save()
        return HttpResponseRedirect(reverse("index"))

    return render(request, "network/edit.html", {
        "request": request,
        "post": post
    })
    

@login_required
def follow(request, account):
    user = User.objects.get(username=account)
    def following_status():
        is_following = False
        followed_users = request.user.follows.all()
        if user in followed_users:
            is_following = True
        return is_following
    
    if request.method == "GET":
        return JsonResponse({
            "following": following_status()
        })
    
    elif request.method == "POST":
        following = following_status()
        if not following and user != request.user:
            request.user.follows.add(user)
        else:
            request.user.follows.remove(user)
        following = following_status()
        return JsonResponse({
            "following": following
        })

    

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
            return render(request, "network/login.html", {
                "message": "Invalid username and/or password."
            })
    else:
        return render(request, "network/login.html")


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
            return render(request, "network/register.html", {
                "message": "Passwords must match."
            })

        # Attempt to create new user
        try:
            user = User.objects.create_user(username, email, password)
            user.save()
            
        except IntegrityError:
            return render(request, "network/register.html", {
                "message": "Username already taken."
            })
        login(request, user)
        return HttpResponseRedirect(reverse("index"))
    else:
        return render(request, "network/register.html")

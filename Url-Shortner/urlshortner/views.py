from django.shortcuts import render
from django.contrib.auth import authenticate, login, logout
from django.db import IntegrityError
from django.http import HttpResponse, HttpResponseRedirect, JsonResponse
from django.urls import reverse
from .models import User, Route
from django.contrib.auth.decorators import login_required
import json


# Create your views here.
def redirect_view(request, username, url):
    try:
        route = Route.objects.get(name=url, owner__username=username)
        return HttpResponseRedirect(route.link)
    except Route.DoesNotExist:
        return HttpResponse("URL not found.", status=404)

@login_required
def index(request):
    return render(request, "createurl.html")

@login_required
def createurl(request):
    if request.method == "POST":
        try:
            # If the request body is JSON (e.g. from fetch), parse it.
            if request.content_type == 'application/json':
                try:
                    payload = json.loads(request.body.decode('utf-8'))
                except json.JSONDecodeError:
                    return JsonResponse({"error": "Invalid JSON."}, status=400)
                name = payload.get('name')
                link = payload.get('url')
            else:
                name = request.POST.get('name')
                link = request.POST.get('url')

            if not name or not link:
                return JsonResponse({"error": "Both 'name' and 'url' are required."}, status=400)

            owner = request.user

            if Route.objects.filter(name=name, owner=owner).exists():
                return JsonResponse({"error": "A URL with this name already exists."}, status=400)
            route = Route(name=name, link=link, owner=owner)
            route.save()
            return JsonResponse({"shortened_url": "URL created successfully."})
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)
    else:
        return HttpResponse("Invalid request method.", status=400)

@login_required
def deleteurl(request):
    if request.method == "POST":
        try:
            # If the request body is JSON (e.g. from fetch), parse it.
            if request.content_type == 'application/json':
                try:
                    payload = json.loads(request.body.decode('utf-8'))
                except json.JSONDecodeError:
                    return JsonResponse({"error": "Invalid JSON."}, status=400)
                name = payload.get('name')
            else:
                name = request.POST.get('name')

            if not name:
                return JsonResponse({"error": "Both 'name' and 'url' are required."}, status=400)

            owner = request.user

            if Route.objects.filter(name=name, owner=owner).exists():
                Route.objects.filter(name=name, owner=owner).delete()
                return JsonResponse({"success": "URL deleted successfully."})
            else:
                return JsonResponse({"error": "No URL with this name exists."}, status=400)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)
    else:
        return HttpResponse("Invalid request method.", status=400)




@login_required
def linkslist(request):
    routes = Route.objects.filter(owner=request.user)
    routes_data = [{"name": route.name, "link": route.link} for route in routes]
    return JsonResponse({"urls": routes_data})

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
            return render(request, "login.html", {
                "message": "Invalid username and/or password."
            })
    else:
        return render(request, "login.html")


def logout_view(request):
    logout(request)
    return HttpResponseRedirect(reverse("index"))


def register(request):
    if request.method == "POST":
        username = request.POST["username"]

        # Ensure password matches confirmation
        password = request.POST["password"]
        confirmation = request.POST["confirmation"]
        if password != confirmation:
            return render(request, "register.html", {
                "message": "Passwords must match."
            })

        # Attempt to create new user
        try:
            user = User.objects.create_user(username=username, password=password)
            user.save()
        except IntegrityError:
            return render(request, "register.html", {
                "message": "Username already taken."
            })
        login(request, user)
        return HttpResponseRedirect(reverse("index"))
    else:
        return render(request, "register.html")
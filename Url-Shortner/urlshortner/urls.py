from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("u/<str:username>/<str:url>", views.redirect_view, name="redirect"),
    path("linkslist", views.linkslist, name="linkslist"),
    path("createurl", views.createurl, name="createurl"),
    path("login", views.login_view, name="login"),
    path("logout", views.logout_view, name="logout"),
    path('deleteurl', views.deleteurl, name='deleteurl'),
    path("register", views.register, name="register")
]

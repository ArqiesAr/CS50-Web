from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("newlisting", views.newlisting, name="newlisting"),
    path("categories", views.categories, name="categories"),
    path("categories/<str:category>", views.linkcategory, name="categorieslist"),
    path("listing/<int:listingid>", views.listing, name="listing"),
    path("watchlist", views.watchlist, name="watchlist"),
    path("login", views.login_view, name="login"),
    path("logout", views.logout_view, name="logout"),
    path("register", views.register, name="register")
]

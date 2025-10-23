
from django.urls import path

from . import views

urlpatterns = [
    path("login", views.login_view, name="login"),
    path("logout", views.logout_view, name="logout"),
    path("register", views.register, name="register"),
    path('newpost', views.new_post, name="newPost"),
    path('following', views.following, name="following"),
    path('user/<str:username>', views.userprofile, name="userprofile"),
    path('follow/<str:account>', views.follow, name="follow"),
    path('like/<int:postid>', views.like_post, name="like"),
    path('edit/<int:postid>', views.edit_post, name="edit"),
    path('', views.index, name="index")
    
]

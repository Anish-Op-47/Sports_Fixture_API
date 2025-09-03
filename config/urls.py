from django.contrib import admin
from django.urls import path, include
from sports.views_site import home, login_view, logout_view

urlpatterns = [
    path("", home, name="home"),
    path("login/", login_view, name="login"),
    path("logout/", logout_view, name="logout"),
    path("admin/", admin.site.urls),
    path("api/sports/", include("sports.api.urls")),
]

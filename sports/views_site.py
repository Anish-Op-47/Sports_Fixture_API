from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.utils.timezone import localdate
from .models import Match, MatchStatus

def home(request):
    today = localdate()
    qs_today = Match.objects.filter(kickoff_at__date=today).select_related("league","home_team","away_team","matchscore")
    qs_live = Match.objects.filter(status=MatchStatus.LIVE).select_related("league","home_team","away_team","matchscore")
    return render(request, "index.html", {"today": qs_today, "live": qs_live})

def login_view(request):
    error = None
    if request.method == "POST":
        u = request.POST.get("username")
        p = request.POST.get("password")
        user = authenticate(request, username=u, password=p)
        if user is not None:
            login(request, user)
            return redirect("home")
        error = "Invalid username or password."
    return render(request, "login.html", {"error": error})

def logout_view(request):
    logout(request)
    return redirect("home")

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import LeagueViewSet, TeamViewSet, PlayerViewSet, MatchViewSet, analytics

router = DefaultRouter()
router.register(r"leagues", LeagueViewSet, basename="leagues")
router.register(r"teams", TeamViewSet, basename="teams")
router.register(r"players", PlayerViewSet, basename="players")
router.register(r"matches", MatchViewSet, basename="matches")

urlpatterns = [
    path("", include(router.urls)),
    path("analytics/", analytics),
]

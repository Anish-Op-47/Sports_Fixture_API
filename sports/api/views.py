from datetime import datetime
from django.utils.dateparse import parse_date
from django.utils.timezone import make_aware, get_default_timezone, localdate
from rest_framework import viewsets, mixins
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.db.models import Avg
from sports.models import League, Team, Player, Match, MatchScore, MatchStatus
from .serializers import (
    LeagueSerializer, TeamSerializer, PlayerSerializer,
    MatchSerializer, MatchScoreSerializer
)
from .permissions import IsAdminOrCoAdminCanWrite

class LeagueViewSet(mixins.ListModelMixin, viewsets.GenericViewSet):
    queryset = League.objects.all()
    serializer_class = LeagueSerializer

class TeamViewSet(mixins.ListModelMixin, viewsets.GenericViewSet):
    queryset = Team.objects.select_related("league")
    serializer_class = TeamSerializer

class PlayerViewSet(mixins.ListModelMixin, viewsets.GenericViewSet):
    queryset = Player.objects.select_related("team")
    serializer_class = PlayerSerializer

class MatchViewSet(mixins.ListModelMixin, mixins.UpdateModelMixin, viewsets.GenericViewSet):
    permission_classes = [IsAdminOrCoAdminCanWrite]
    serializer_class = MatchSerializer

    def get_queryset(self):
        qs = Match.objects.select_related("league","home_team","away_team","matchscore")
        league = self.request.query_params.get("league")
        if league:
            qs = qs.filter(league__code=league)
        status_ = self.request.query_params.get("status")
        if status_:
            qs = qs.filter(status=status_)
        date_str = self.request.query_params.get("date")
        if date_str:
            d = parse_date(date_str)
            if d:
                tz = get_default_timezone()
                start = make_aware(datetime(d.year, d.month, d.day, 0, 0, 0), tz)
                end = make_aware(datetime(d.year, d.month, d.day, 23, 59, 59), tz)
                qs = qs.filter(kickoff_at__range=(start, end))
        return qs.order_by("kickoff_at")

    @action(detail=False, methods=["get"], url_path="live", permission_classes=[AllowAny])
    def live(self, request):
        qs = self.get_queryset().filter(status=MatchStatus.LIVE)
        return Response(MatchSerializer(qs, many=True).data)

    @action(detail=False, methods=["get"], url_path="today", permission_classes=[AllowAny])
    def today(self, request):
        d = localdate()
        request._request.GET._mutable = True
        request.GET["date"] = d.isoformat()
        return Response(MatchSerializer(self.get_queryset(), many=True).data)

    @action(detail=True, methods=["post"], url_path="update-score")
    def update_score(self, request, pk=None):
        match = self.get_queryset().get(pk=pk)
        payload = request.data or {}
        score, _ = MatchScore.objects.get_or_create(match=match)
        score.home_score = int(payload.get("home_score", score.home_score or 0))
        score.away_score = int(payload.get("away_score", score.away_score or 0))
        score.minute = int(payload.get("minute", score.minute or 0))
        score.save()
        if match.status == MatchStatus.SCHEDULED and score.minute is not None:
            match.status = MatchStatus.LIVE
            match.save(update_fields=["status"])
        return Response(MatchSerializer(match).data)

@api_view(["GET"])
@permission_classes([AllowAny])
def analytics(request):
    total = Match.objects.count()
    ongoing = Match.objects.filter(status=MatchStatus.LIVE).count()
    finished = Match.objects.filter(status=MatchStatus.FINISHED).count()

    avg_home = MatchScore.objects.values("match__home_team__name").annotate(avg=Avg("home_score")).order_by()
    avg_away = MatchScore.objects.values("match__away_team__name").annotate(avg=Avg("away_score")).order_by()

    leagues = {}
    for l in League.objects.all():
        leagues[l.code] = {
            "matches": l.matches.count(),
            "live": l.matches.filter(status=MatchStatus.LIVE).count(),
            "finished": l.matches.filter(status=MatchStatus.FINISHED).count(),
        }

    return Response({
        "total_matches": total,
        "ongoing": ongoing,
        "finished": finished,
        "avg_home_scores": list(avg_home),
        "avg_away_scores": list(avg_away),
        "leagues": leagues,
    })

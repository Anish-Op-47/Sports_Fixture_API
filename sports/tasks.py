from celery import shared_task
from datetime import timedelta
from django.utils import timezone
from sports.models import League, Team, Player, Match, MatchScore, MatchStatus
from sports.parsers.demo import build_demo_data, live_tick

@shared_task
def pull_fixtures_window():
    build_demo_data()
    now = timezone.now()
    tz = timezone.get_default_timezone()
    for lg in League.objects.all():
        teams = list(Team.objects.filter(league=lg)[:2])
        if len(teams) < 2:
            continue
        m1, _ = Match.objects.get_or_create(
            league=lg, home_team=teams[0], away_team=teams[1],
            kickoff_at=timezone.make_aware(timezone.datetime(now.year, now.month, now.day, now.hour, max(0, now.minute-10)), tz),
            defaults={"status": MatchStatus.LIVE},
        )
        MatchScore.objects.get_or_create(match=m1, defaults={"minute": 10, "home_score": 0, "away_score": 0})
        m2, _ = Match.objects.get_or_create(
            league=lg, home_team=teams[1], away_team=teams[0],
            kickoff_at=now + timedelta(hours=3),
            defaults={"status": MatchStatus.SCHEDULED},
        )

@shared_task
def pull_live_scores():
    live_tick()

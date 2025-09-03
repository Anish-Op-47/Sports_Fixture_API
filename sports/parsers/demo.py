from django.contrib.auth.models import Group
from sports.models import League, Team, Player, Match, MatchScore, MatchStatus
from random import randint

def build_demo_data():
    Group.objects.get_or_create(name="coadmin")
    leagues = [
        ("EPL","Premier League"),
        ("LALIGA","LaLiga"),
        ("BUNDESLIGA","Bundesliga"),
        ("LIGUE1","Ligue 1"),
    ]
    for code, name in leagues:
        lg, _ = League.objects.get_or_create(code=code, defaults={"name": name})
        ta, _ = Team.objects.get_or_create(league=lg, name=f"{name.split()[0]} A")
        tb, _ = Team.objects.get_or_create(league=lg, name=f"{name.split()[0]} B")
        Player.objects.get_or_create(team=ta, name=f"{ta.name} Player 1", defaults={"position":"FWD"})
        Player.objects.get_or_create(team=ta, name=f"{ta.name} Player 2", defaults={"position":"MID"})
        Player.objects.get_or_create(team=tb, name=f"{tb.name} Player 1", defaults={"position":"DEF"})
        Player.objects.get_or_create(team=tb, name=f"{tb.name} Player 2", defaults={"position":"GK"})

def live_tick():
    from sports.models import Match
    live_matches = Match.objects.filter(status=MatchStatus.LIVE)
    for m in live_matches:
        sc, _ = MatchScore.objects.get_or_create(match=m)
        sc.minute = (sc.minute or 0) + 1
        if randint(1, 10) == 1:
            if randint(0,1) == 0:
                sc.home_score += 1
            else:
                sc.away_score += 1
        sc.save()
        if sc.minute >= 95:
            m.status = MatchStatus.FINISHED
            m.save(update_fields=["status"])

from django.db import models

class League(models.Model):
    code = models.CharField(max_length=16, unique=True)
    name = models.CharField(max_length=64)
    def __str__(self): return self.name

class Team(models.Model):
    league = models.ForeignKey(League, on_delete=models.CASCADE, related_name="teams")
    name = models.CharField(max_length=64)
    def __str__(self): return self.name

class Player(models.Model):
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name="players")
    name = models.CharField(max_length=64)
    position = models.CharField(max_length=32, blank=True, null=True)
    def __str__(self): return self.name

class MatchStatus(models.TextChoices):
    SCHEDULED = "SCHEDULED", "Scheduled"
    LIVE = "LIVE", "Live"
    FINISHED = "FINISHED", "Finished"

class Match(models.Model):
    league = models.ForeignKey(League, on_delete=models.CASCADE, related_name="matches")
    home_team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name="home_matches")
    away_team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name="away_matches")
    kickoff_at = models.DateTimeField()
    status = models.CharField(max_length=16, choices=MatchStatus.choices, default=MatchStatus.SCHEDULED)
    def __str__(self):
        return f"{self.league.name}: {self.home_team} vs {self.away_team}"

class MatchScore(models.Model):
    match = models.OneToOneField(Match, on_delete=models.CASCADE)
    minute = models.PositiveIntegerField(blank=True, null=True)
    home_score = models.IntegerField(default=0)
    away_score = models.IntegerField(default=0)
    def __str__(self): return f"{self.match}: {self.home_score}-{self.away_score} ({self.minute}')"

class MatchDetail(models.Model):
    match = models.ForeignKey(Match, on_delete=models.CASCADE, related_name="details")
    event_type = models.CharField(max_length=32)
    minute = models.PositiveIntegerField()
    description = models.CharField(max_length=200, blank=True, null=True)

class MatchLineup(models.Model):
    match = models.ForeignKey(Match, on_delete=models.CASCADE, related_name="lineup")
    team = models.ForeignKey(Team, on_delete=models.CASCADE)
    player = models.ForeignKey(Player, on_delete=models.CASCADE)
    position = models.CharField(max_length=16, blank=True, null=True)
    is_starting = models.BooleanField(default=True)

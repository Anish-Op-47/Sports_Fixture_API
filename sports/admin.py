from django.contrib import admin
from .models import League, Team, Player, Match, MatchScore, MatchDetail, MatchLineup

@admin.register(League)
class LeagueAdmin(admin.ModelAdmin):
    list_display = ("code","name")

@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ("name","league")
    list_filter = ("league",)

@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    list_display = ("name","team","position")
    list_filter = ("team",)

class MatchScoreInline(admin.StackedInline):
    model = MatchScore
    extra = 0

@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    list_display = ("league","home_team","away_team","kickoff_at","status")
    list_filter = ("league","status")
    search_fields = ("home_team__name","away_team__name")
    inlines = [MatchScoreInline]

@admin.register(MatchDetail)
class MatchDetailAdmin(admin.ModelAdmin):
    list_display = ("match","event_type","minute","description")

@admin.register(MatchLineup)
class MatchLineupAdmin(admin.ModelAdmin):
    list_display = ("match","team","player","position","is_starting")
    list_filter = ("team","is_starting")

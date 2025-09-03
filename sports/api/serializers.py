from rest_framework import serializers
from sports.models import League, Team, Player, Match, MatchScore, MatchDetail, MatchLineup

class LeagueSerializer(serializers.ModelSerializer):
    class Meta:
        model = League
        fields = ["id","code","name"]

class TeamSerializer(serializers.ModelSerializer):
    league = serializers.SlugRelatedField(read_only=True, slug_field="code")
    class Meta:
        model = Team
        fields = ["id","name","league"]

class PlayerSerializer(serializers.ModelSerializer):
    team = serializers.SlugRelatedField(read_only=True, slug_field="name")
    class Meta:
        model = Player
        fields = ["id","name","position","team"]

class MatchScoreSerializer(serializers.ModelSerializer):
    class Meta:
        model = MatchScore
        fields = ["minute","home_score","away_score"]

class MatchSerializer(serializers.ModelSerializer):
    league = serializers.SlugRelatedField(read_only=True, slug_field="code")
    home_team = serializers.SlugRelatedField(read_only=True, slug_field="name")
    away_team = serializers.SlugRelatedField(read_only=True, slug_field="name")
    score = MatchScoreSerializer(source="matchscore", read_only=True)
    class Meta:
        model = Match
        fields = ["id","league","home_team","away_team","kickoff_at","status","score"]

class MatchDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = MatchDetail
        fields = ["event_type","minute","description"]

class MatchLineupSerializer(serializers.ModelSerializer):
    team = serializers.SlugRelatedField(read_only=True, slug_field="name")
    player = serializers.SlugRelatedField(read_only=True, slug_field="name")
    class Meta:
        model = MatchLineup
        fields = ["team","player","position","is_starting"]

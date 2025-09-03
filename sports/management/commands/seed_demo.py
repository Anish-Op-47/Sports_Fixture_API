from django.core.management.base import BaseCommand
from sports.parsers.demo import build_demo_data
from sports.tasks import pull_fixtures_window, pull_live_scores

class Command(BaseCommand):
    help = "Seed demo leagues/teams and create demo matches (one live, one upcoming)"
    def handle(self, *args, **kwargs):
        build_demo_data()
        pull_fixtures_window()
        pull_live_scores()
        self.stdout.write(self.style.SUCCESS("Demo data seeded."))

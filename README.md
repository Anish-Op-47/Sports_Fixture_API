# Sports Fixture API System (Backend-heavy + Basic HTML)
- Django + DRF + Celery (no django-celery-beat)
- Models: League, Team, Player, Match, MatchScore, MatchDetail, MatchLineup (User is built-in)
- Permissions: Admin, Regular, Co-Admin (group name: coadmin)
- Endpoints: leagues, teams, players, matches (list/live/today/update-score), analytics
- HTML: very basic pages (home + login)

## Run (Windows CMD)
```cmd
py -m venv .venv
.venv\Scripts\activate.bat
pip install --upgrade pip
pip install -r requirements.txt

python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser

:: seed demo data (creates leagues/teams & sample matches)
python manage.py seed_demo

:: run server
python manage.py runserver

:: run celery worker + beat (needs Redis running on localhost:6379)
celery -A config worker -B -l info
```
Open: http://127.0.0.1:8000/

## REST Endpoints
- `GET /api/sports/leagues/`
- `GET /api/sports/teams/`
- `GET /api/sports/players/`
- `GET /api/sports/matches/?league=EPL&date=2025-08-31`
- `GET /api/sports/matches/today/`
- `GET /api/sports/matches/live/`
- `POST /api/sports/matches/{id}/update-score/` (admin/coadmin)
- `GET /api/sports/analytics/`

# Soccer Cloud | Cloud-based soccer statistics

**Graduate team project · UTSA · CS 5573 Cloud Computing · Fall 2026**

Soccer Cloud turns external football data into a web application for browsing match results, live scores, standings, tournament rounds and match statistics. The project demonstrates API integration, modular software architecture, data transformation and deployment on Google App Engine.

- [Portfolio case study: Alan Eduardo Alvarado Juarez](docs/project-case-study.md)
- [Architecture and technical decisions](docs/architecture.md)
- [Technical report (portfolio edition, PDF)](docs/Soccer_Cloud_Technical_Report_Portfolio.pdf)
- [Live application](https://soccer-cloud-project.uc.r.appspot.com/?timezone=America%2FMexico_City) (accessible as reported by the project author on December 30, 2026; data availability may vary)
- [Academic demo video](https://utsa.hosted.panopto.com/Panopto/Pages/Viewer.aspx?id=6e5f70b0-9c98-427f-9cc4-b5160010a5df) (public recording, as confirmed by the project author)

## Project highlights

| Challenge | Implemented approach |
|---|---|
| External data integration | Centralized API-Football service |
| API quota and data freshness | Four cache lifetimes, from 30 seconds to 24 hours |
| Diverse competition formats | Data processing for standings, tournament phases and knockout ties |
| Cloud runtime constraints | App Engine Standard with writable temporary cache storage |
| Data presentation | Responsive Jinja2 pages and server-generated Matplotlib charts |

The academic report records 21 successful checks at submission. Original automated test scripts are not included in the current repository. No current uptime, latency or cost-savings claims are made.

## Application preview

*Screenshots from the Fall 2026 project report; they represent the application at submission.*

![Competition catalog showing domestic and continental leagues](docs/images/competition-catalog.jpg)

| Tournament navigation | Match statistics |
|---|---|
| ![Knockout stage with aggregate scores](docs/images/knockout-stage.jpg) | ![Match statistics and comparison bars](docs/images/match-statistics.jpg) |

[Match results](docs/images/match-results.jpg) · [Live matches](docs/images/live-matches.jpg) · [Match chart](docs/images/match-chart.jpg) · [Standings chart](docs/images/standings-chart.jpg)

## System architecture

![Soccer Cloud runtime and deployment workflow](docs/images/architecture.jpg)

The deployment was initiated with Google Cloud CLI and built with Cloud Build; GitHub was used for source control, not as an automated deployment pipeline. [Redacted App Engine deployment evidence](docs/images/app-engine-versions-redacted.jpg) · [Redacted Cloud Build history](docs/images/cloud-build-redacted.jpg).

## 1. Project Overview

The project has three goals:

1. Understand the basic functionality of Google App Engine by developing and deploying a cloud-based web service in Python 3.
2. Understand how an external API is used from Python in a cloud environment, by integrating API-Football to retrieve match results, league standings, match statistics, and live match information.
3. Process the retrieved data and display it with tables, charts, and other visualizations.

The application uses a modular architecture that separates API communication, data processing, routing, and frontend presentation.

**Status:** Completed and deployed at academic submission. The author reported the site accessible on December 30, 2026. The paid API subscription was purchased for one month; live data and continued availability are not guaranteed. The application is an academic demonstration, not a maintained production service.

## 2. Technology Stack

| Component | Technology |
|---|---|
| Cloud platform | Google App Engine Standard (python313 runtime, us-central) |
| Build and deploy | Google Cloud Build, Google Cloud CLI (`gcloud`) |
| Backend | Python 3.13, Flask, Gunicorn |
| Frontend | HTML, CSS, JavaScript, Jinja2 |
| Charts | Matplotlib (Agg backend, PNG images generated in memory) |
| Soccer data | API-Football v3 (Mega plan) |
| Caching | Flask-Caching (file cache) |
| Configuration | Environment variables (`env_variables.yaml` on App Engine, `.env` locally) |
| Version control | Git and GitHub |

## 3. Project Structure

```text
soccer-cloud-project/
├── main.py                    # Creates the Flask app and registers routes
├── app.yaml                   # App Engine configuration (python313 runtime)
├── .gcloudignore              # Files excluded from App Engine uploads
├── requirements.txt
├── config/
│   ├── constants.py
│   └── competition_config.py
├── routes/
│   ├── matches.py             # /, /live, /match/<id>, /match/<id>/chart.png
│   ├── competitions.py        # /competitions, /competitions/<id>, points chart
│   └── errors.py
├── services/
│   └── football_api.py        # All API-Football requests, with caching
├── utils/
│   ├── charts.py              # Matplotlib charts
│   ├── stats_processing.py    # Match statistics for the match page
│   ├── match_processing.py
│   ├── fixture_processing.py
│   ├── competition_processing.py
│   ├── competition_structure.py
│   ├── knockout_processing.py
│   ├── standings_processing.py
│   └── timezone_utils.py
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── match_detail.html
│   ├── competitions.html
│   ├── competition_detail.html
│   ├── 404.html
│   └── components/
└── static/
    ├── css/
    └── js/
```

### Main components

**`main.py`** initializes the Flask application, configures caching, and registers the routes. App Engine starts this `app` object with Gunicorn automatically.

**`routes/`** handles HTTP requests and renders pages or chart images.

**`services/football_api.py`** sends every request to API-Football and caches responses. Cache lifetimes match how quickly the data changes: 30 seconds for live scores, 60 seconds for a single match, one hour for fixtures, standings, and the current round, and one day for league catalogs and round lists.

**`utils/`** transforms API responses into structures for the templates and draws the Matplotlib charts.

**`templates/`** and **`static/`** contain the Jinja2 pages, reusable components, styling, and client-side JavaScript.

## 4. Running Locally

### Prerequisites

- Python 3.13 (3.11 or later also works)
- Git
- An API-Football account and API key

### Step 1: Clone the repository

```bash
git clone https://github.com/Edgier23/soccer-cloud-project.git
cd soccer-cloud-project
```

### Step 2: Install dependencies

```bash
python -m pip install -r requirements.txt
```

On Windows, use `py -m pip install -r requirements.txt` if `python` is not recognized. The `tzdata` package in `requirements.txt` provides the time zone data that Windows lacks.

### Step 3: Configure the API key

Create a file named `.env` in the project root:

```dotenv
API_FOOTBALL_KEY=your_api_key_here
```

Alternatively, set `API_FOOTBALL_KEY` as an environment variable.

**Security:** never commit `.env` or `env_variables.yaml`. Both are listed in `.gitignore`.

During the project, the free plan was limited to 100 requests per day and seasons 2022–2024. The team used the Mega plan for current-season data. Check current provider terms before running or deploying.

### Step 4: Run the application

```bash
python main.py
```

Open http://127.0.0.1:5000 in a browser. Press `Ctrl + C` to stop the server.

## 5. Deploying to Google App Engine

### One-time setup

1. Create a Google Cloud project, link billing, and create an App Engine application (region `us-central`).
2. Enable the Cloud Build API.
3. Install the Google Cloud CLI and run `gcloud init`, selecting the project.

### Configuration files

`app.yaml`:

```yaml
runtime: python313

includes:
  - env_variables.yaml
```

Create `env_variables.yaml` (not committed to GitHub):

```yaml
env_variables:
  API_FOOTBALL_KEY: "your_api_key_here"
```

`.gcloudignore` keeps `.git`, caches, and local files out of the upload while still uploading `env_variables.yaml`.

App Engine's file system is read-only except `/tmp`, so the app automatically stores its cache in `/tmp/cache` and Matplotlib's configuration in `/tmp/matplotlib` when it runs on App Engine.

### Deploy

```bash
gcloud app deploy
gcloud app browse
```

On Windows PowerShell, use `gcloud.cmd app deploy` if script execution is blocked. View logs with `gcloud app logs tail -s default`.

## 6. Application Features

### Match Results (`/`)

Today's fixtures and results, grouped by competition, with team logos, scores, match status, and times in the visitor's time zone. Each match links to its statistics page.

### Live Matches (`/live`)

Matches currently in progress with the match minute. The page refreshes every 60 seconds.

### Competitions (`/competitions`)

A catalog of featured domestic leagues, continental competitions, international competitions, and country competitions.

### Competition Details (`/competitions/<id>`)

- Opens on the current season; seasons from 2020 onward can be selected.
- **Standings:** single-table leagues, multi-group competitions, and multi-phase tournaments, each with a Matplotlib points chart.
- **Matches:** fixtures by round, opening on the round currently being played; each match links to its statistics page.
- **Knockout:** two-legged ties and brackets where the API provides knockout data.

### Match Statistics (`/match/<id>`)

Scoreboard, venue, goal scorers (with penalty and own-goal labels), and side-by-side bars for possession, shots, shots on target, corners, fouls, offsides, cards, and pass accuracy, plus a Matplotlib head-to-head chart.

### Charts

Charts are drawn on the server with Matplotlib and returned as PNG images:

- `/match/<id>/chart.png`: head-to-head match statistics.
- `/competitions/<id>/<season>/points.png`: points per team for a standings table.

Chart routes reuse the same API-service cache; a cache miss can still trigger an upstream request.

## 7. API-Football Integration

| Endpoint | Purpose |
|---|---|
| `/leagues` | Competition metadata and seasons |
| `/fixtures` | Fixtures by date, live matches (`live=all`), and single matches with events and statistics (`id=`) |
| `/fixtures/rounds` | Competition rounds and the current round (`current=true`) |
| `/standings` | League and group standings |

All requests send the key in the `x-apisports-key` header. Not every competition or season provides the same information, so features adapt to the data returned by the API.

## 8. Testing

- Each feature was tested locally and on the live App Engine site.
- Routes were checked with Flask's test client against mocked API responses (all pages, both charts, the current-round default, API-failure fallbacks, and not-found pages).
- The team tested the live site with a shared page-by-page checklist, including phone-sized screens.

## 9. Development Guidelines

1. Keep HTTP route handlers in `routes/`.
2. Keep external API communication in `services/`.
3. Place data transformation, business logic, and charts in `utils/`.
4. Use Jinja2 templates and reusable components for pages.
5. Keep CSS and JavaScript in `static/`.
6. Test locally before pushing to GitHub, and test the live site after deploying.
7. Never commit API keys, environment files, or local Python environments.

## 10. Contributors (Group 08)

- Alan Eduardo Alvarado Juarez
- Jonathan J. De Koning
- Joseph Antonio Figueroa

The submitted group report credits all three members equally across design, implementation, cloud deployment, testing, documentation, and the demo. The [portfolio report](docs/Soccer_Cloud_Technical_Report_Portfolio.pdf) preserves the earlier role-specific breakdown.

## 11. Academic Purpose

This project was created for educational purposes as part of CS 5573 Cloud Computing at UTSA. Generative AI supported brainstorming, development, troubleshooting, technical explanations and report editing; the team remained responsible for decisions, implementation, validation and accuracy.

Soccer information and related assets are provided by API-Football and their respective data owners. Soccer Cloud is not affiliated with the soccer leagues or teams represented in the application.

# Soccer Cloud

A cloud-based soccer information web application developed as a final project for the Cloud Computing course at the University of Texas at San Antonio (UTSA).

Soccer Cloud provides an interface for exploring soccer competitions, viewing match results, and accessing historical league standings using data from API-Football.

The application is built with Python, Flask, Jinja2, HTML, CSS, and JavaScript.

## 1. Project Overview

The goal of Soccer Cloud is to develop a web application that retrieves and displays soccer information from an external API and can be deployed to a cloud platform.

The application focuses on:

- Soccer matches and results.
- International and domestic competitions.
- Historical league standings.
- Selected match statistics, subject to API availability.
- A responsive interface for browsing soccer information.

The project is designed with a modular architecture that separates API communication, data processing, routing, and frontend presentation.

**Development status:** In progress. The competition catalog and match browsing functionality have been implemented. Competition detail pages and standings integration are being developed and tested. Additional match statistics and cloud deployment are planned.

## 2. Technology Stack

| Component | Technology |
|---|---|
| Backend | Python 3.11, Flask |
| Frontend | HTML, CSS, JavaScript, Jinja2 |
| Soccer data | API-Football v3 |
| Caching | Flask-Caching |
| Configuration | Python dotenv |
| Version control | Git and GitHub |
| Cloud platform | Google App Engine (planned) |

## 3. Project Structure

The project follows a modular structure:

```text
soccer-cloud-project/
├── main.py
├── config/
│   ├── constants.py
│   └── competition_config.py
├── routes/
│   ├── matches.py
│   ├── competitions.py
│   └── errors.py
├── services/
│   └── football_api.py
├── utils/
│   ├── timezone_utils.py
│   ├── match_processing.py
│   ├── competition_processing.py
│   └── standings_processing.py
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── competitions.html
│   ├── competition_detail.html
│   ├── 404.html
│   └── components/
├── static/
│   ├── css/
│   └── js/
├── requirements.txt
├── .gitignore
└── README.md
```

Some additional development and testing files may also be present.

### Main components

**`main.py`** initializes the Flask application and registers the application routes.

**`routes/`** handles HTTP requests and renders the corresponding pages.

**`services/football_api.py`** manages requests to API-Football and integrates response caching.

**`utils/`** contains reusable functions for transforming API responses into data structures suitable for the frontend.

**`templates/`** contains Jinja2 templates and reusable interface components.

**`static/`** contains application styling and client-side JavaScript.

## 4. Installation and Setup

### Prerequisites

Before running Soccer Cloud, install:

- Python 3.11
- Anaconda or another compatible Python environment manager
- Git
- An API-Football account and API key

### Step 1 — Clone the repository

```bash
git clone <repository-url>
cd soccer-cloud-project
```

Replace `<repository-url>` with the GitHub repository URL.

### Step 2 — Create a Python environment

Using Anaconda Prompt:

```bash
conda create -n soccer-cloud python=3.11
conda activate soccer-cloud
```

If the environment already exists, only activate it:

```bash
conda activate soccer-cloud
```

### Step 3 — Install dependencies

From the project root:

```bash
python -m pip install -r requirements.txt
```

### Step 4 — Configure API-Football

Soccer Cloud uses API-Football v3 to retrieve soccer information.

1. Create an account at https://www.api-football.com/
2. Obtain your API key.
3. Create a file named `.env` in the project root.
4. Add the following variable:

```dotenv
API_FOOTBALL_KEY=your_api_key_here
```

Replace `your_api_key_here` with your actual key.

**Security:** The `.env` file must not be committed or uploaded to GitHub. Each contributor should use their own local configuration.

API-Football subscription limits and historical data availability may vary depending on the selected plan.

### Step 5 — Run the application

From the project directory, with the environment activated:

```bash
python main.py
```

Open the local development server in a browser:

http://127.0.0.1:5000

To stop the server, press `Ctrl + C` in the terminal.

## 5. Application Features

### Home — Matches

The home page displays soccer fixtures and match results for a selected date.

It includes:

- Competition and team information.
- Team logos and match scores.
- Match status and scheduling information.
- Timezone-aware dates and times.
- Matches organized by competition.

### Competitions Catalog

The competitions page provides a navigable catalog of soccer leagues and tournaments.

The catalog contains:

- Featured domestic leagues.
- Featured continental competitions.
- International competitions.
- Country-specific competitions.
- Competition logos and geographic information.

The catalog is dynamically generated from API-Football data.

### Competition Details

Individual competition pages are accessed using a route such as:

```text
/competitions/39
```

The detail view is designed to display:

- Competition name and logo.
- Country or geographic category.
- Competition type.
- Available season selection.
- Standings, where supported.

### Standings

The standings processor supports different structures returned by API-Football, including:

- Single-table leagues.
- Competitions with multiple groups.
- Competitions containing multiple tournament phases.

The data transformation has been tested using Premier League, UEFA Champions League, and Liga MX historical standings.

### Features Under Development

- Complete competition detail views.
- Historical match browsing by season.
- Selected match statistics.
- Statistical visualizations.
- Knockout-round presentation where sufficient API data is available.
- Deployment to Google App Engine.

## 6. API-Football Integration

The application retrieves soccer data through API-Football v3.

Relevant API endpoints include:

| Endpoint | Purpose |
|---|---|
| `/leagues` | Competition metadata and seasons |
| `/fixtures` | Fixtures and match results |
| `/standings` | League and group standings |
| `/fixtures/rounds` | Competition rounds |
| `/fixtures/statistics` | Match statistics |

Not all endpoints are currently integrated into the interface.

The application uses caching to reduce repeated API calls and help manage subscription request limits.

**Important:** Not every competition or season provides the same information. Features should adapt to the data returned by the API rather than assume that every tournament uses the same format.

## 7. Development Guidelines

To maintain a consistent project structure:

1. Keep HTTP route handlers inside `routes/`.
2. Keep external API communication inside `services/`.
3. Place data transformation and business logic inside `utils/`.
4. Use Jinja2 templates for page structure and reusable components.
5. Keep CSS and JavaScript in their corresponding `static/` directories.
6. Avoid hardcoding competition-specific tournament rules when the available API data can determine the display.
7. Test changes locally before submitting them to GitHub.
8. Never commit API keys, environment files, or local Python environments.

### Recommended Git Workflow

Each contributor should work on a separate branch for substantial features.

Create a branch:

```bash
git checkout main
git pull origin main
git checkout -b feature/your-feature
```

After making changes:

```bash
git status
git add .
git commit -m "Describe the implemented feature"
git push -u origin feature/your-feature
```

Submit a pull request for review before merging into `main`.

This helps prevent teammates from overwriting each other's changes.

## 8. Testing

The project includes development scripts to inspect API responses and validate data processing.

Examples:

```bash
python test_leagues.py
python test_competition_processing.py
python test_standings.py
python test_standings_processing.py
```

Some tests make requests to API-Football and therefore may consume API quota.

## 9. Cloud Deployment

Google App Engine is the intended deployment platform.

Cloud deployment configuration, production environment variables, and the final hosted application will be documented as development progresses.

## 10. Contributors

Soccer Cloud is being developed as a collaborative Cloud Computing course project at UTSA.

Contributors:

- Alan Alvarado
- Joseph
- Jonathan

Development tasks and contributions will be tracked through GitHub commits and pull requests.

## 11. Academic Purpose

This project was created for educational purposes as part of a university Cloud Computing course.

Soccer information and related assets are provided by API-Football and their respective data owners. Soccer Cloud is not affiliated with the soccer leagues or teams represented in the application.
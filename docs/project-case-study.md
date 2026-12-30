# Soccer Cloud — Portfolio case study

**Alan Eduardo Alvarado Juarez | MS Information Technology, UTSA | Fall 2026**

## Context and objective

As a soccer fan, I proposed a cloud-hosted soccer statistics application for our three-person graduate project. The academic schedule made it important to select a data source that let us focus on software design and cloud configuration rather than collecting the data ourselves. Our team evaluated providers and selected API-Football for its coverage and free prototype tier.

## Solution

The team integrated API-Football with a Python/Flask application, separated API access from routing and data processing, and deployed the service on Google App Engine Standard. The application supports daily fixtures, live matches, competition standings, tournament rounds, knockout ties and match statistics.

## Individual contribution

I defined the project scope, initiated the modular Flask application, and developed its API integration, early caching, match results, competition catalog, standings, fixture navigation, knockout visualization, time-zone and country-based browsing logic, and initial UI. The country catalog used a configured default rather than automatic location personalization. I also prepared the earlier technical report. The [initial implementation](https://github.com/Edgier23/soccer-cloud-project/commit/d36f910) and [tournament and knockout commit](https://github.com/Edgier23/soccer-cloud-project/commit/fe88387) support these technical contributions.

The project was collaborative. The submitted academic report credits Alan Eduardo Alvarado Juarez, Jonathan J. De Koning and Joseph Antonio Figueroa equally across project phases. Our earlier report provides the individual role breakdown: Joseph led cloud configuration and deployment and contributed live matches, statistics, server-side charts and UI refinements; Jonathan contributed functional validation and the demonstration. See the [portfolio edition of the technical report](Soccer_Cloud_Technical_Report_Portfolio.pdf).

## Engineering decisions

- Select an existing sports-data API rather than building a data collection platform from scratch. The 100-request daily free plan supported initial prototyping; the team upgraded for current-season access during later testing.
- Choose Flask with Joseph because of prior framework experience; use Google App Engine because Joseph's cloud experience reduced implementation risk.
- Separate API communication, data transformation, routes and presentation to improve maintainability.
- Handle different tournament structures, including multi-phase competitions and knockout ties.
- Use differentiated cache lifetimes to balance data freshness and upstream request consumption.
- Adapt file-based caching and chart generation to App Engine's writable temporary directory.

## Evidence and limitations

The team delivered a deployed application. The final academic report documents 21 successful mocked route checks at submission, as well as browser and live-site validation. The repository contains source code and deployment configuration, but not the original automated test scripts or completed checklist. Current deployment availability, API subscription and performance metrics have not been independently verified.

![Competition knockout stage](images/knockout-stage.jpg)

Generative AI supported brainstorming, development, troubleshooting, explanations and writing. The team remained responsible for technical decisions and validation.

## Professional relevance

Systems integration, requirements analysis, technical solution design, API integration, Python development, cloud computing, data transformation and collaborative delivery.

[Return to project overview](../README.md)

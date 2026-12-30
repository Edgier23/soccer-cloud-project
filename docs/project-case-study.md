# Soccer Cloud — Portfolio case study

**Alan Eduardo Alvarado Juarez | MS Information Technology, UTSA | Fall 2026**

## Context and objective

A three-person graduate project to build a cloud-hosted soccer statistics application using an external data provider. The objective was to demonstrate cloud deployment, API integration and useful data presentation within the academic schedule.

## Solution

The team integrated API-Football with a Python/Flask application, separated API access from routing and data processing, and deployed the service on Google App Engine Standard. The application supports daily fixtures, live matches, competition standings, tournament rounds, knockout ties and match statistics.

## Individual contribution

My recorded contributions include the initial application implementation and subsequent dynamic tournament navigation and knockout-stage support. These changes established the application structure, API integration, data-processing foundations and competition interfaces. The [commit history](https://github.com/Edgier23/soccer-cloud-project/commits/main/) provides supporting evidence.

The project was collaborative. The original academic documentation credits Alan Eduardo Alvarado Juarez, Jonathan J. De Koning and Joseph Antonio Figueroa equally across design, implementation, deployment, testing, documentation and demonstration. Later live-match, statistics, chart and deployment work is not presented as my exclusive contribution.

## Engineering decisions

- Use an existing sports-data API rather than building a data collection platform from scratch.
- Separate API communication, data transformation, routes and presentation to improve maintainability.
- Handle different tournament structures, including multi-phase competitions and knockout ties.
- Use differentiated cache lifetimes to balance data freshness and upstream request consumption.
- Adapt file-based caching and chart generation to App Engine's writable temporary directory.

## Evidence and limitations

The team delivered a deployed application and documented 21 successful checks in its final academic report. The repository contains source code and deployment configuration, but not the original automated test scripts. Current deployment availability, API subscription and performance metrics have not been independently verified.

## Professional relevance

Systems integration, requirements analysis, technical solution design, API integration, Python development, cloud computing, data transformation and collaborative delivery.

[Return to project overview](../README.md)

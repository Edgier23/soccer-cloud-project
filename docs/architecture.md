# Architecture and technical decisions

## Runtime architecture

```mermaid
flowchart LR
    B[Browser] -->|HTTPS| F[Flask / Gunicorn on App Engine]
    F --> R[Route handlers]
    R --> S[API service]
    S --> C[File cache]
    S -->|REST on cache miss| A[API-Football]
    R --> U[Data processing utilities]
    U --> J[Jinja2 templates]
    U --> M[Matplotlib PNG charts]
    J --> B
    M --> B
```

## Deployment workflow

```mermaid
flowchart LR
    D[Developer workstation] -->|Git push| G[GitHub]
    D -->|gcloud app deploy| CB[Cloud Build]
    CB --> AE[App Engine version]
```

GitHub stores source code; deployment was initiated through the Google Cloud CLI, not an automated GitHub CI/CD pipeline.

## Cache strategy

| Data | TTL |
|---|---|
| Live matches | 30 seconds |
| Match details | 60 seconds |
| Fixtures, standings, current round | 1 hour |
| League catalog, round lists | 24 hours |

The strategy reduces repeated upstream requests while respecting different freshness needs. The file cache is instance-local; a shared distributed cache would be a future improvement, not an implemented feature.

## Security and runtime

API credentials are supplied through environment configuration rather than committed source files. App Engine uses writable temporary directories for cache and Matplotlib configuration. See the [README](../README.md) for setup instructions.

## Validation

The academic report documents local browser checks, mocked Flask route checks and deployed-site testing. The original automated test files are not present in this repository. No benchmark or production-scale reliability claim is made.

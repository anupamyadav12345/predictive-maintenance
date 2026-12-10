
# Predictive Maintenance - Runbook

## Prerequisites
- Docker Desktop
- Git

## Setup
1. Clone the repository.
2. Create a `.env` file in the project root.
3. Add the following configuration:

   ALERT_WEBHOOK_URL=

## Run Application

Build and start containers:

```bash
docker compose up --build
```

## Application URLs

- Dashboard: http://localhost:8501
- API: http://localhost:8000
- API Documentation: http://localhost:8000/docs
- Health Check: http://localhost:8000/health

## Stop Application

```bash
docker compose down
```

## View Logs

```bash
docker compose logs api
docker compose logs dashboard
```

## Troubleshooting

- Check that Docker Desktop is running.
- Check API logs if predictions are unavailable.
- Verify model and dataset files exist.
- Ensure dependencies match the model training environment.

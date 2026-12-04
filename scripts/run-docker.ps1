<#
.SYNOPSIS
  Starts the Duolingo Clone full-stack application and observability stack via Docker Compose.
#>

Write-Host "🦉 Starting Duolingo Clone container stack..." -ForegroundColor Green
docker compose up --build -d

Write-Host "`nServices status:" -ForegroundColor Cyan
docker compose ps

Write-Host "`nEndpoints available:" -ForegroundColor Yellow
Write-Host "  - Frontend Web UI:    http://localhost:3000"
Write-Host "  - FastAPI Backend:    http://localhost:8000"
Write-Host "  - Swagger Docs:       http://localhost:8000/docs"
Write-Host "  - Prometheus Server:  http://localhost:9091 (shifted to avoid Jenkins on 9090)"
Write-Host "  - Grafana Dashboards: http://localhost:3001 (admin / admin)"

#!/bin/bash
set -e

echo "🦉 Starting Duolingo Clone container stack..."
docker compose up --build -d

echo ""
echo "Services status:"
docker compose ps

echo ""
echo "Endpoints available:"
echo "  - Frontend Web UI:    http://localhost:3000"
echo "  - FastAPI Backend:    http://localhost:8000"
echo "  - Swagger Docs:       http://localhost:8000/docs"
echo "  - Prometheus Server:  http://localhost:9091 (shifted to avoid Jenkins on 9090)"
echo "  - Grafana Dashboards: http://localhost:3001 (admin / admin)"

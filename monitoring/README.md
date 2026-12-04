# 📊 Duolingo Clone — Prometheus & Grafana Observability

This directory contains configuration, datasources, and pre-built Grafana dashboards for monitoring application performance, API throughput, latency percentiles, error rates, and system resources.

---

## 📈 Architecture Flow

```
[FastAPI App /metrics] \
                        ---> [Prometheus Server :9090] ---> [Grafana Dashboards :3001]
[Node Exporter :9100]  /
```

- **FastAPI Instrumentation**: Custom Prometheus metrics middleware recording request rate, HTTP status codes, latency histograms (`duolingo_http_request_duration_seconds`), and learner counts.
- **Node Exporter**: Host-level CPU, RAM, disk I/O, and network telemetry.
- **Prometheus**: Automated scraping every 10 seconds.
- **Grafana**: Auto-provisioned dashboards on port `3001` with real-time graphs for:
  - Backend Service Health (UP)
  - Processed HTTP Requests Total
  - 95th Percentile Response Latency (p95)
  - HTTP 5xx Error Rate %
  - Request Throughput by Endpoint (req/s)
  - Latency Trends (p50 / p95)

# Market_Research_Agent_Signoz

## 👁️ Observability with SigNoz (Hackathon Integration)
This agent is designed to be fully observable using **OpenTelemetry** and **SigNoz**. Since AI agents involve variable API latency and unpredictable logic paths, monitoring is critical.

**What is Tracked:**
* **Distributed Tracing:** The core agent logic (`agent.py`) is wrapped in OpenTelemetry spans to track the exact time taken for the LLM to synthesize data vs. search the web.
* **Error Tracking:** API rate limits or failed search queries are caught in the trace.

**To run this with SigNoz locally:**
1. Ensure SigNoz is running (via Docker or Cloud).
2. Install dependencies: `pip install opentelemetry-api opentelemetry-sdk opentelemetry-exporter-otlp`
3. Export your endpoint: `export OTEL_EXPORTER_OTLP_ENDPOINT="http://localhost:4317"`
4. Run the agent: `python agent.py`

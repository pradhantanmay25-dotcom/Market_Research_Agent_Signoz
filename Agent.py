import os
from opentelemetry import trace
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from openinference.instrumentation.google_adk import GoogleADKInstrumentor

# --- 1. SigNoz OpenTelemetry Setup ---
# This tells SigNoz the name of your project
resource = Resource.create({"service.name": "market-research-agent"})
provider = TracerProvider(resource=resource)

# Connects to the SigNoz Endpoint 
signoz_endpoint = os.getenv("OTEL_EXPORTER_OTLP_ENDPOINT", "http://localhost:4318/v1/traces")
exporter = OTLPSpanExporter(endpoint=signoz_endpoint)
provider.add_span_processor(BatchSpanProcessor(exporter))
trace.set_tracer_provider(provider)

# MAGIC STEP: Auto-instruments all ADK LLM calls and tool usage!
GoogleADKInstrumentor().instrument()
# -------------------------------------

# --- 2. Your Core Agent Code ---
from google.adk.agents.llm_agent import Agent
from google.adk.tools import google_search

# Ensure the variable name is explicitly 'root_agent'
root_agent = Agent(
    model='gemini-2.0-flash',
    name='market_research',
    description='A professional Market Research Director that manages research tasks.',
    instruction='You are an expert Research Director. Your goal is to manage a research workflow to produce a high-quality Market Analysis Report.',
    tools=[google_search],
)

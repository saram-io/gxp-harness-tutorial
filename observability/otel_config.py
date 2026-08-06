import os
os.environ["OTEL_EXPORTER_OTLP_ENDPOINT"]=f"{os.getenv('LANGFUSE_BASE_URL','https://cloud.langfuse.com')}/api/public/otel"

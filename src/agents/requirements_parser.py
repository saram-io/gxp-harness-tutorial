import os
from pydantic_ai import Agent
from .models import RequirementsParserOutput
from src.harness.prompt_registry import REGISTRY

model_name = os.getenv("MODEL_NAME", "openai:gpt-4o" if os.getenv("OPENAI_API_KEY") else "test")
prompt_version=REGISTRY.get("requirements_parser","2.3")
agent=Agent(
    model=model_name,
    system_prompt=prompt_version.text,
    output_type=RequirementsParserOutput,
    model_settings={"temperature":0.0},
    retries=1,
)

@agent.tool
def read_sop(doc_id: str) -> str:
    approved=["SOP-QA-042","SOP-VAL-011"]
    if doc_id not in approved:
        raise PermissionError(f"Doc {doc_id} not in approved set - blocked by harness")
    return f"Content of {doc_id} v3.1"

@agent.tool
def search_registry(query: str) -> list:
    return ["REQ-001","REQ-002"]

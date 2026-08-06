from pydantic_ai import Agent
from .models import CheckerVerdict
from src.harness.prompt_registry import REGISTRY
prompt_version=REGISTRY.get("evidence_reviewer","1.0")
agent=Agent(
    model="openai:gpt-4o-mini",
    system_prompt=prompt_version.text,
    output_type=CheckerVerdict,
    model_settings={"temperature":0.0},
    instrument=True,
)

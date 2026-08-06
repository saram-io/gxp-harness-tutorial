import os
from pydantic_ai import Agent
from .models import CheckerVerdict
from src.harness.prompt_registry import REGISTRY

model_name = os.getenv("MODEL_NAME", "openai:gpt-4o-mini" if os.getenv("OPENAI_API_KEY") else "test")
prompt_version=REGISTRY.get("evidence_reviewer","1.0")
agent=Agent(
    model=model_name,
    system_prompt=prompt_version.text,
    output_type=CheckerVerdict,
    model_settings={"temperature":0.0},
)

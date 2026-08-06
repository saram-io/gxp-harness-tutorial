import os
from pydantic_ai import Agent
from .models import RiskAssessmentOutput
from src.harness.prompt_registry import REGISTRY

model_name = os.getenv("MODEL_NAME", "openai:gpt-4o" if os.getenv("OPENAI_API_KEY") else "test")
prompt_version=REGISTRY.get("risk_assessor","1.1")
agent=Agent(
    model=model_name,
    system_prompt=prompt_version.text,
    output_type=RiskAssessmentOutput,
    model_settings={"temperature":0.1},
)

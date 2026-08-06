from pydantic_ai import Agent
from .models import RiskAssessmentOutput
from src.harness.prompt_registry import REGISTRY
prompt_version=REGISTRY.get("risk_assessor","1.1")
agent=Agent(
    model="openai:gpt-4o",
    system_prompt=prompt_version.text,
    output_type=RiskAssessmentOutput,
    model_settings={"temperature":0.1},
    instrument=True,
)

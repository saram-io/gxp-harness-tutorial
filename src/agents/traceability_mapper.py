from pydantic_ai import Agent
from pydantic import BaseModel
from typing import List
class MappingOutput(BaseModel):
    mappings: List[dict]
    confidence: float
agent=Agent(
    model="openai:gpt-4o",
    system_prompt="You are Traceability Mapper. Scope: Maps parsed requirements to existing test case IDs; does NOT draft new tests and does NOT modify RTM. Strict extraction.",
    output_type=MappingOutput,
    model_settings={"temperature":0.0},
    instrument=True,
)

from pydantic_ai import Agent
from .models import OQTestScript
agent=Agent(
    model="openai:gpt-4o",
    system_prompt="You are Test Design Agent. Creates OQ test protocols per GAMP 5. Must contain 9 sections. Cite sources. If insufficient info, return cannot_determine.",
    output_type=OQTestScript,
    model_settings={"temperature":0.1},
    instrument=True,
)

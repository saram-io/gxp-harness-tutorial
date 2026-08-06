import os
from pydantic_ai import Agent
from .models import OQTestScript

model_name = os.getenv("MODEL_NAME", "openai:gpt-4o" if os.getenv("OPENAI_API_KEY") else "test")
agent=Agent(
    model=model_name,
    system_prompt="You are Test Design Agent. Creates OQ test protocols per GAMP 5. Must contain 9 sections. Cite sources. If insufficient info, return cannot_determine.",
    output_type=OQTestScript,
    model_settings={"temperature":0.1},
)

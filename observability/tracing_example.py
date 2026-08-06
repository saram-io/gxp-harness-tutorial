import os
import asyncio
from pydantic_ai import Agent
from src.harness.prompt_registry import REGISTRY
from observability.langfuse_setup import setup_langfuse
from src.harness.audit import audit_log
from dotenv import load_dotenv
load_dotenv()
setup_langfuse()
model_name = os.getenv("MODEL_NAME", "openai:gpt-4o" if os.getenv("OPENAI_API_KEY") else "test")
prompt_ver=REGISTRY.get("requirements_parser","2.3")
agent=Agent(model=model_name, system_prompt=prompt_ver.text, model_settings={"temperature":0.0})

@agent.tool_plain
def read_sop(doc_id: str) -> str:
    return f"Content of {doc_id} - only latest effective version"

async def run_with_full_trace():
    result=await agent.run("Parse requirements from URS-001: System shall enforce dual sign-off per 21 CFR Part 11. Source: URS-001")
    print(result.output)
    audit_log(agent_id="requirements_parser", model_version="gpt-4o-2024-08-06", prompt_hash=prompt_ver.hash, inputs=["URS-001"], retrieved=[{"doc":"SOP-QA-042","version":"3.1","chunk":"c7f2"}], output=str(result.output), confidence=0.92)

if __name__=="__main__":
    asyncio.run(run_with_full_trace())

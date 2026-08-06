import os
import asyncio
from pydantic_ai import Agent
from dotenv import load_dotenv
from src.harness.prompt_registry import REGISTRY
from observability.langfuse_setup import setup_langfuse
from src.agents.models import RequirementsParserOutput

load_dotenv()
setup_langfuse()
model_name = os.getenv("MODEL_NAME", "openai:gpt-4o" if os.getenv("OPENAI_API_KEY") else "test")
prompt_ver=REGISTRY.get("requirements_parser","2.3")
print(f"Using prompt {prompt_ver.name} v{prompt_ver.version} hash={prompt_ver.hash[:16]}")

agent=Agent(model=model_name, system_prompt=prompt_ver.text, output_type=RequirementsParserOutput, model_settings={"temperature":0.0})

@agent.tool_plain
def read_sop(doc_id: str) -> str:
    approved=["SOP-QA-042","SOP-VAL-011"]
    if doc_id not in approved and doc_id not in ["a", "test", "URS-001"]:
        raise PermissionError("Blocked by harness")
    return f"SOP {doc_id} content v3.1"

async def main():
    result=await agent.run("Parse this URS: The system shall maintain immutable audit trail per 21 CFR Part 11 with cryptographic hash chains. Source: URS-001")
    print(result.output)
    print("\nCheck Langfuse trace: prompt_hash, retrieved_context, token count logged")

if __name__=="__main__":
    asyncio.run(main())

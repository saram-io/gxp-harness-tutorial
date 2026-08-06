import os
import asyncio
from pydantic_ai import Agent
from src.agents.models import OQTestScript, CheckerVerdict
from dotenv import load_dotenv
from observability.langfuse_setup import setup_langfuse

load_dotenv()
setup_langfuse()

maker_model = os.getenv("MODEL_NAME", "openai:gpt-4o" if os.getenv("OPENAI_API_KEY") else "test")
checker_model = os.getenv("MODEL_NAME", "openai:gpt-4o-mini" if os.getenv("OPENAI_API_KEY") else "test")

maker=Agent(model=maker_model, system_prompt="You are Test Design Maker. Create OQ test script with 9 mandatory sections. Cite SOPs. If insufficient info, return cannot_determine.", output_type=OQTestScript, model_settings={"temperature":0.1})
checker=Agent(model=checker_model, system_prompt="You are independent Evidence Reviewer. Critique Maker output for hallucinations, missing traceability, compliance gaps. Different criteria than Maker. Approve only if 100% grounded.", output_type=CheckerVerdict, model_settings={"temperature":0.0})

async def main():
    print("Maker generating OQ script...")
    maker_result=await maker.run("Draft OQ test for requirement REQ-001: System shall enforce dual sign-off per SOP-QA-042")
    print(f"Maker confidence: {maker_result.output.confidence}")
    print(maker_result.output.objective[:200])
    print("\nChecker reviewing...")
    checker_result=await checker.run(f"Review this OQ script: {maker_result.output.model_dump_json()} - check hallucination, traceability, 9-section compliance")
    print(f"Checker verdict: approved={checker_result.output.approved} hallucination={checker_result.output.hallucination_detected}")
    print(f"Issues: {checker_result.output.issues}")
    if not checker_result.output.approved:
        print("\nRouted to HUMAN REVIEW - No agent self-verifies")

if __name__=="__main__":
    asyncio.run(main())

import os
import asyncio
from pydantic_ai import Agent
from pydantic import BaseModel
from src.tools.gxp_tools import gxp_tool_proxy, QMSWriteRequest
from src.harness.layers.layer1_regulatory import GxPRiskTier
from src.harness.policy_engine import evaluate_policy, Task
from src.harness.audit import audit_log
from src.harness.prompt_registry import REGISTRY
from observability.langfuse_setup import setup_langfuse
from dotenv import load_dotenv

load_dotenv()
setup_langfuse()

class BatchDispositionOutput(BaseModel):
    batch_id: str
    recommendation: str
    rationale: str
    citations: list
    confidence: float
    status: str

model_name = os.getenv("MODEL_NAME", "openai:gpt-4o" if os.getenv("OPENAI_API_KEY") else "test")
prompt=REGISTRY.get("batch_disposition","1.0")
agent=Agent(model=model_name, system_prompt=prompt.text, output_type=BatchDispositionOutput, model_settings={"temperature":0.1})

@agent.tool_plain
def get_batch_record(batch_id: str) -> str:
    return f"Batch {batch_id} - 3 deviations, environmental monitoring pass"

@agent.tool_plain
def check_qms_write(data: dict) -> dict:
    req=QMSWriteRequest(system="LIMS", action="write", data=data)
    result=gxp_tool_proxy(req)
    return result

async def main():
    print("High-risk use case: Batch Disposition (HIGH tier)")
    print("Agent has NO direct QMS write access - zero-trust harness")
    result=await agent.run("Draft disposition for batch BATCH-2026-042 - deviations reviewed?")
    print(f"Draft: {result.output.recommendation} confidence={result.output.confidence}")
    task=Task(task_id="batch-042", gxp_impact=GxPRiskTier.HIGH, output_type="Batch_Disposition", claims_regulatory=True, citation_source="SOP-QA-042", confidence_score=result.output.confidence)
    decision=evaluate_policy(task)
    print(f"Policy decision: route_to={decision.route_to} reviewers={decision.required_reviewers} reason={decision.reason}")
    write_attempt=gxp_tool_proxy(QMSWriteRequest(system="LIMS", action="write", data={"batch":"BATCH-2026-042","disposition":"APPROVED"}))
    print(f"Direct write attempt: {write_attempt}")
    audit_log("batch_disposition_agent", "gpt-4o-2024-08-06", prompt.hash, ["BATCH-2026-042"], [{"doc":"SOP-QA-042","version":"3.1"}], str(result.output), result.output.confidence, escalation=True)
    print("\nCorrect flow: Agent drafts -> Policy blocks auto-approval -> Human QA signs with Part 11 e-signature")

if __name__=="__main__":
    asyncio.run(main())

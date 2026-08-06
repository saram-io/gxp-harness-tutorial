import asyncio
from src.harness.layers.layer2_orchestration import AgentRegistry, AgentVersion
from src.harness.orchestrator import DeterministicOrchestrator, OrchestrationStep
from datetime import datetime, timedelta, timezone

async def main():
    print("Blog: LLM stochasticity is contained INSIDE each subagent box, never in routing logic")
    registry=AgentRegistry()
    for agent_id in ["requirements_parser","risk_assessor","traceability_mapper","test_designer"]:
        registry.register(AgentVersion(agent_id=agent_id, version="2.3", prompt_hash="sha256:abc", model_version="gpt-4o", risk_tier="HIGH", validation_status="VALIDATED", intended_use="GxP validation", expiration_date=datetime.now(timezone.utc)+timedelta(days=90)))
    orch=DeterministicOrchestrator(registry)
    orch.add_step(OrchestrationStep(step_id="phase1_req", agent_id="requirements_parser", input_schema={"docs":"list"}, output_schema={"requirements":"list"}))
    orch.add_step(OrchestrationStep(step_id="phase1_risk", agent_id="risk_assessor", input_schema={}, output_schema={}, depends_on=["requirements_parser"]))
    orch.add_step(OrchestrationStep(step_id="phase2_trace", agent_id="traceability_mapper", input_schema={}, output_schema={}, depends_on=["requirements_parser"]))
    orch.add_step(OrchestrationStep(step_id="phase2_test", agent_id="test_designer", input_schema={}, output_schema={}, depends_on=["traceability_mapper"]))
    state=await orch.run({"system_docs":["LIMS shall support 21 CFR Part 11"]}, risk_use_case="test_design")
    print(f"\nDeterministic run complete. Replayable via run_id={orch.run_id}")

if __name__=="__main__":
    asyncio.run(main())

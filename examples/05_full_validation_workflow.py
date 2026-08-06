import asyncio
from src.harness.layers.layer2_orchestration import AgentRegistry, AgentVersion
from src.harness.orchestrator import DeterministicOrchestrator, OrchestrationStep
from datetime import datetime, timedelta, timezone

async def simulate_human_gate(gate_name: str, description: str):
    print(f"\n{gate_name}: {description}")
    print("   Required: SME + QA dual sign-off, Part 11 e-signature")
    print(f"   Approved by QA_Sarah (eSig captured)")
    await asyncio.sleep(0.5)

async def main():
    print("Phase 1: PLANNING -> Gate1 -> Phase 2: SPEC -> Gate2 -> Phase 3: EXEC -> Gate3 -> Phase 4: REPORTING -> eSig")
    registry=AgentRegistry()
    for aid in ["requirements_parser","risk_assessor","traceability_mapper","test_designer","evidence_reviewer"]:
        registry.register(AgentVersion(agent_id=aid, version="2.3", prompt_hash="sha256:abc", model_version="gpt-4o", risk_tier="MEDIUM", validation_status="VALIDATED", intended_use="Validation", expiration_date=datetime.now(timezone.utc)+timedelta(days=90)))
    orch1=DeterministicOrchestrator(registry)
    orch1.add_step(OrchestrationStep(step_id="req", agent_id="requirements_parser", input_schema={}, output_schema={}))
    orch1.add_step(OrchestrationStep(step_id="risk", agent_id="risk_assessor", input_schema={}, output_schema={}, depends_on=["requirements_parser"]))
    await orch1.run({"docs":["URS for MES upgrade"]})
    await simulate_human_gate("Human Review Gate #1", "Approve GAMP class, risk, test strategy")
    orch2=DeterministicOrchestrator(registry)
    orch2.add_step(OrchestrationStep(step_id="test_design", agent_id="test_designer", input_schema={}, output_schema={}))
    orch2.add_step(OrchestrationStep(step_id="trace", agent_id="traceability_mapper", input_schema={}, output_schema={}, depends_on=["test_designer"]))
    await orch2.run({"requirements":["REQ-001"]})
    await simulate_human_gate("Human Review Gate #2", "Approve test protocols and initial RTM")
    orch3=DeterministicOrchestrator(registry)
    orch3.add_step(OrchestrationStep(step_id="exec", agent_id="test_designer", input_schema={}, output_schema={}))
    await orch3.run({"test_protocol":"TC-OQ-042"})
    await simulate_human_gate("Human Review Gate #3", "Approve test execution results")
    print("\nPhase 4: REPORTING -> Documentation Agent -> Compliance Agent -> Final e-Signature")
    print("Validation complete - all evidence in WORM, RTM 100% complete")

if __name__=="__main__":
    asyncio.run(main())

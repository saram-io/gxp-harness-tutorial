import asyncio
from src.harness.layers.layer2_orchestration import AgentRegistry, AgentVersion
from src.harness.orchestrator import DeterministicOrchestrator, OrchestrationStep
from datetime import datetime, timedelta, timezone

async def main():
    registry=AgentRegistry()
    registry.register(AgentVersion(agent_id="requirements_parser", version="2.3", prompt_hash="sha256:a3f2c9", model_version="gpt-4o-2024-08-06", risk_tier="HIGH", validation_status="VALIDATED", intended_use="Parse URS", expiration_date=datetime.now(timezone.utc)+timedelta(days=90)))
    registry.register(AgentVersion(agent_id="risk_assessor", version="1.1", prompt_hash="sha256:b4e1", model_version="gpt-4o-2024-08-06", risk_tier="MEDIUM", validation_status="VALIDATED", intended_use="Risk assess", expiration_date=datetime.now(timezone.utc)+timedelta(days=90)))
    orch=DeterministicOrchestrator(registry)
    orch.add_step(OrchestrationStep(step_id="s1", agent_id="requirements_parser", input_schema={}, output_schema={}))
    orch.add_step(OrchestrationStep(step_id="s2", agent_id="risk_assessor", input_schema={}, output_schema={}, depends_on=["requirements_parser"]))
    await orch.run({"docs":["URS for LIMS"]}, risk_use_case="batch_disposition")

if __name__=="__main__":
    asyncio.run(main())

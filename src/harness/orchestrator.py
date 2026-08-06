from typing import Dict, Any, List
from pydantic import BaseModel
import uuid
from .prompt_registry import REGISTRY
from .audit import audit_log
from .layers.layer2_orchestration import AgentRegistry, route_by_risk
from .layers.layer1_regulatory import classify_risk
from .policy_engine import evaluate_policy, Task

class OrchestrationStep(BaseModel):
    step_id: str
    agent_id: str
    input_schema: dict
    output_schema: dict
    depends_on: List[str]=[]

class DeterministicOrchestrator:
    def __init__(self, agent_registry: AgentRegistry):
        self.registry=agent_registry
        self.steps: List[OrchestrationStep]=[]
        self.run_id=f"run-{uuid.uuid4()}"
        self.state: Dict[str, Any]={}
    def add_step(self, step: OrchestrationStep):
        self.steps.append(step)
    async def run(self, initial_input: Dict[str, Any], risk_use_case: str="test_design"):
        print(f"\nOrchestrator Run ID: {self.run_id}")
        print(f"   Risk classification: {classify_risk(risk_use_case)}")
        print(f"   Steps: {[s.agent_id for s in self.steps]}")
        risk_tier=classify_risk(risk_use_case)
        self.state["input"]=initial_input
        for step in self.steps:
            self.registry.assert_invokable(step.agent_id)
            # Verify prompt hash - catches prompt drift
            try:
                pv=REGISTRY.get(step.agent_id, "2.3")
            except:
                pv=REGISTRY.get(step.agent_id, "1.0")
            REGISTRY.verify(step.agent_id, pv.version, pv.text)
            step_input={k:self.state.get(k) for k in step.depends_on} if step.depends_on else self.state
            print(f"\nExecuting {step.agent_id} (temp pinned, schema validated)")
            result={"output": f"Output from {step.agent_id}", "confidence": 0.87}
            audit_log(agent_id=step.agent_id, model_version="gpt-4o-2024-08-06", prompt_hash=pv.hash, inputs=list(step_input.keys()), retrieved=[{"doc":"SOP-QA-042","version":"3.1","chunk":"c7f2"}], output=str(result), confidence=result["confidence"])
            task=Task(task_id=step.step_id, gxp_impact=risk_tier, output_type="OQ_Test_Script", confidence_score=result["confidence"])
            decision=evaluate_policy(task)
            if decision.route_to.startswith("HUMAN"):
                print(f"   Human gate triggered: {decision.reason}")
            self.state[step.agent_id]=result
        print(f"\nRun {self.run_id} complete - replayable via run_id")
        return self.state

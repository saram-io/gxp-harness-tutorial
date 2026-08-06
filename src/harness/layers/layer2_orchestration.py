
from pydantic import BaseModel
from typing import Dict, Optional
from datetime import datetime, timezone
from .layer1_regulatory import GxPRiskTier

class AgentVersion(BaseModel):
    agent_id: str
    version: str
    prompt_hash: str
    model_version: str
    risk_tier: GxPRiskTier
    validation_status: str
    intended_use: str
    expiration_date: datetime
    def is_invokable(self) -> bool:
        now = datetime.now(timezone.utc)
        exp = self.expiration_date if self.expiration_date.tzinfo else self.expiration_date.replace(tzinfo=timezone.utc)
        return self.validation_status=="VALIDATED" and now < exp

class AgentRegistry:
    def __init__(self):
        self._agents: Dict[str, AgentVersion] = {}
    def register(self, agent: AgentVersion):
        self._agents[agent.agent_id]=agent
    def get(self, agent_id: str) -> Optional[AgentVersion]:
        return self._agents.get(agent_id)
    def assert_invokable(self, agent_id: str):
        ag=self.get(agent_id)
        if not ag or not ag.is_invokable():
            raise PermissionError(f"Agent {agent_id} not validated or expired - blocked by harness")

def route_by_risk(risk: GxPRiskTier, confidence: float) -> str:
    if risk==GxPRiskTier.HIGH:
        return "HUMAN_REVIEW_MANDATORY"
    if risk==GxPRiskTier.MEDIUM:
        if confidence < 0.85:
            return "HUMAN_REVIEW"
        return "HUMAN_ON_THE_LOOP"
    return "AUTO_APPROVED"

def verify_prompt_hash(prompt_text: str, expected_hash: str) -> bool:
    actual="sha256:"+hashlib.sha256(prompt_text.encode()).hexdigest()[:12]
    return actual==expected_hash

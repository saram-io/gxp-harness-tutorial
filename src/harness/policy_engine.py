from pydantic import BaseModel
from typing import List, Optional
from .layers.layer1_regulatory import GxPRiskTier

class Task(BaseModel):
    task_id: str
    gxp_impact: GxPRiskTier
    output_type: str
    claims_regulatory: bool=False
    citation_source: Optional[str]=None
    confidence_score: float=1.0
    tool_error_rate_1h: float=0.0

class PolicyDecision(BaseModel):
    required_reviewers: List[str]=[]
    must_contain_fields: List[str]=[]
    must_have_citation: bool=False
    block_release: bool=False
    route_to: str="AUTO"
    activate_safe_mode: bool=False
    reason: str=""

def evaluate_policy(task: Task) -> PolicyDecision:
    decision=PolicyDecision()
    if task.gxp_impact==GxPRiskTier.HIGH:
        decision.required_reviewers=["SME","QA"]
        decision.route_to="HUMAN_REVIEW_MANDATORY"
        decision.reason+="HIGH risk requires SME+QA; "
    if task.output_type=="OQ_Test_Script":
        decision.must_contain_fields=["Objective","Scope","Prerequisites","Test Data","Steps","Expected Results","Acceptance Criteria","Requirement Traceability","Signature Blocks"]
        decision.reason+="OQ script must contain 9 sections; "
    if task.claims_regulatory:
        decision.must_have_citation=True
        decision.reason+="Regulatory claim requires citation; "
    approved_docs=["SOP-QA-042","SOP-VAL-011","GAMP5","21 CFR Part 11"]
    if task.citation_source and task.citation_source not in approved_docs:
        decision.block_release=True
        decision.reason+=f"Citation {task.citation_source} not approved; "
    if task.confidence_score < 0.85:
        decision.route_to="HUMAN_REVIEW"
        decision.reason+=f"Confidence {task.confidence_score} < 0.85; "
    if task.tool_error_rate_1h > 0.005:
        decision.activate_safe_mode=True
        decision.reason+=f"Error rate {task.tool_error_rate_1h} > 0.5%; "
    return decision

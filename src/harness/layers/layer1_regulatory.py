
from enum import Enum
from pydantic import BaseModel
from typing import List, Dict

class GxPRiskTier(str, Enum):
    HIGH="HIGH"
    MEDIUM="MEDIUM"
    LOW="LOW"

class Regulation(str, Enum):
    CFR_21_PART_11="21 CFR Part 11"
    EU_ANNEX_11="EU Annex 11"
    ICH_Q9="ICH Q9"
    ICH_Q10="ICH Q10"
    GAMP5="GAMP 5"

REGULATORY_MAP: Dict[str, List[Regulation]] = {
    "batch_disposition": [Regulation.CFR_21_PART_11, Regulation.EU_ANNEX_11, Regulation.ICH_Q10],
    "test_design": [Regulation.GAMP5, Regulation.ICH_Q9],
    "sop_search": [Regulation.CFR_21_PART_11],
}

class SoDPolicy(BaseModel):
    action: str
    required_roles: List[str]
    dual_signoff: bool

SOD_POLICIES = [
    SoDPolicy(action="agent_deploy", required_roles=["AI_Platform_Owner","QA"], dual_signoff=True),
    SoDPolicy(action="prompt_change", required_roles=["SME","QA"], dual_signoff=True),
    SoDPolicy(action="high_risk_approval", required_roles=["SME","QA"], dual_signoff=True),
]

def classify_risk(use_case: str) -> GxPRiskTier:
    if use_case in ["batch_disposition","batch_release","ae_triage"]:
        return GxPRiskTier.HIGH
    if use_case in ["capa_drafting","deviation_draft","sop_rag"]:
        return GxPRiskTier.MEDIUM
    return GxPRiskTier.LOW

def get_applicable_regs(use_case: str) -> List[Regulation]:
    return REGULATORY_MAP.get(use_case, [Regulation.GAMP5])

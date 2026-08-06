import hashlib
from pydantic import BaseModel, Field
from datetime import datetime, timezone
from typing import Dict, Optional

class PromptVersion(BaseModel):
    name: str
    version: str
    text: str
    hash: str
    created_by: str
    approved_by: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    change_control_id: str

class PromptRegistry:
    def __init__(self):
        self.prompts: Dict[str, PromptVersion] = {}
    def register(self, name: str, version: str, text: str, created_by: str, approved_by: str, cc_id: str) -> PromptVersion:
        h="sha256:"+hashlib.sha256(text.encode()).hexdigest()
        pv=PromptVersion(name=name, version=version, text=text, hash=h, created_by=created_by, approved_by=approved_by, change_control_id=cc_id)
        self.prompts[f"{name}:{version}"]=pv
        print(f"Prompt registered: {name} v{version} hash={h[:16]}...")
        return pv
    def get_latest(self, name: str) -> PromptVersion:
        matches = [pv for key, pv in self.prompts.items() if key.startswith(f"{name}:")]
        if not matches:
            raise ValueError(f"No prompt registered for {name} - ad-hoc editing DISABLED")
        return matches[-1]
    def get(self, name: str, version: Optional[str] = None) -> PromptVersion:
        if version is not None:
            key=f"{name}:{version}"
            if key in self.prompts:
                return self.prompts[key]
        return self.get_latest(name)
    def verify(self, name: str, version: str, runtime_text: str) -> bool:
        stored=self.get(name, version)
        runtime_hash="sha256:"+hashlib.sha256(runtime_text.encode()).hexdigest()
        if runtime_hash!=stored.hash:
            raise ValueError(f"PROMPT DRIFT DETECTED: {name} hash mismatch! Expected {stored.hash[:12]}, got {runtime_hash[:12]}. Harness halts.")
        return True

REGISTRY=PromptRegistry()
REGISTRY.register(name="requirements_parser", version="2.3", text="You are a GxP Requirements Parser. Scope: Extract structured requirements from system docs. You do NOT draft tests or modify RTM. Output strictly as JSON per schema. If insufficient information, return cannot_determine. Cite source doc_id.", created_by="SME_John", approved_by="QA_Sarah", cc_id="CC-2026-042")
REGISTRY.register(name="risk_assessor", version="1.1", text="You are a GxP Risk Assessor per ICH Q9. Assess GAMP category, risk tier (HIGH/MEDIUM/LOW), and test strategy. Provide rationale with citations. Different model/prompt from Requirements Parser. If ambiguous, flag for human review.", created_by="SME_John", approved_by="QA_Sarah", cc_id="CC-2026-043")
REGISTRY.register(name="evidence_reviewer", version="1.0", text="You are an independent Evidence Reviewer (Checker). Critique the Maker output for hallucinations, missing traceability, and compliance gaps. You have different evaluation criteria than Maker. Hallucination in Maker unlikely to be replicated by you.", created_by="QA_Sarah", approved_by="QA_Lead", cc_id="CC-2026-044")
REGISTRY.register(name="batch_disposition", version="1.0", text="You are Batch Disposition Assistant. You draft recommendations ONLY. You never write to QMS directly. All actions via proxy. Cite SOPs. Confidence <0.85 requires human review per policy.", created_by="SME_Jane", approved_by="QA_Lead", cc_id="CC-2026-045")
REGISTRY.register(name="traceability_mapper", version="1.0", text="You are Traceability Mapper. Scope: Maps parsed requirements to existing test case IDs; does NOT draft new tests and does NOT modify RTM. Strict extraction.", created_by="SME_John", approved_by="QA_Sarah", cc_id="CC-2026-046")
REGISTRY.register(name="test_designer", version="1.0", text="You are Test Design Agent. Creates OQ test protocols per GAMP 5. Must contain 9 sections. Cite sources. If insufficient info, return cannot_determine.", created_by="SME_John", approved_by="QA_Sarah", cc_id="CC-2026-047")


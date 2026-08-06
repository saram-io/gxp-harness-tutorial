from pydantic import BaseModel, Field
from typing import List, Optional, Literal
from enum import Enum

class AgentType(str, Enum):
    EXTRACTIVE="extractive"
    JUDGMENT="judgment"

class RequirementsParserInput(BaseModel):
    system_docs: List[str]=Field(description="List of system document texts")
    doc_ids: List[str]

class RiskAssessmentInput(BaseModel):
    requirements: List[str]
    system_classification: str

class TraceabilityInput(BaseModel):
    requirements: List[str]
    existing_test_ids: List[str]

class Requirement(BaseModel):
    req_id: str
    text: str
    source_doc: str
    confidence: float
    status: Literal["extracted","cannot_determine","insufficient_information"]="extracted"
    citation: Optional[str]=None

class RequirementsParserOutput(BaseModel):
    requirements: List[Requirement]
    agent_type: AgentType=AgentType.EXTRACTIVE
    model_version: str="gpt-4o-2024-08-06"
    prompt_hash: str
    tool_allowlist: List[str]=["read_sop","search_registry"]

class RiskAssessmentOutput(BaseModel):
    gamp_category: Literal["Cat 3","Cat 4","Cat 5"]
    risk_tier: Literal["HIGH","MEDIUM","LOW"]
    test_strategy: str
    rationale: str
    confidence: float
    citations: List[str]
    agent_type: AgentType=AgentType.JUDGMENT
    status: Literal["assessed","insufficient_information","escalate_to_human"]="assessed"

class OQTestScript(BaseModel):
    objective: str
    scope: str
    prerequisites: str
    test_data: str
    steps: List[str]
    expected_results: List[str]
    acceptance_criteria: str
    requirement_traceability: List[str]
    signature_blocks: List[str]
    confidence: float=0.87
    groundedness_score: float=0.0

class CheckerVerdict(BaseModel):
    approved: bool
    issues: List[str]
    hallucination_detected: bool
    missing_traceability: List[str]
    correction: Optional[str]=None

class BatchDispositionOutput(BaseModel):
    batch_id: str
    recommendation: str
    rationale: str
    citations: List[str]
    confidence: float
    status: str

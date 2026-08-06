from pydantic import BaseModel, Field
from typing import List
from datetime import datetime, timezone

class RAGChunk(BaseModel):
    doc_id: str
    version: str
    chunk_id: str
    hash: str
    effective_date: datetime
    obsolete: bool=False
    text: str

class LineageRecord(BaseModel):
    input_id: str
    source_system: str
    processing_steps: List[str]
    output_id: str
    retrieved_chunks: List[RAGChunk]
    timestamp: datetime=Field(default_factory=lambda: datetime.now(timezone.utc))

def alcoa_check(record: dict) -> List[str]:
    violations=[]
    if not record.get("attributable_user"):
        violations.append("ALCOA: Not attributable")
    if not record.get("timestamp"):
        violations.append("ALCOA: Not contemporaneous")
    if not record.get("original_hash"):
        violations.append("ALCOA: Original not preserved")
    return violations

class RAGGovernance:
    def __init__(self, chunks: List[RAGChunk]):
        self.chunks=[c for c in chunks if not c.obsolete]
    def retrieve(self, query: str, top_k=3) -> List[RAGChunk]:
        now = datetime.now(timezone.utc)
        return [c for c in self.chunks if (c.effective_date if c.effective_date.tzinfo else c.effective_date.replace(tzinfo=timezone.utc)) <= now][:top_k]

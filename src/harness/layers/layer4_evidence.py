
import hashlib, json, uuid
from pydantic import BaseModel
from typing import List
from datetime import datetime, timezone
from pathlib import Path

class AuditEvent(BaseModel):
    event_id: str
    timestamp: datetime
    agent_id: str
    model_version: str
    prompt_hash: str
    input_artifacts: List[str]
    retrieved_context: List[dict]
    output_artifact: str
    confidence: float
    escalation: bool
    chain_hash: str

class ImmutableLedger:
    def __init__(self, worm_path: str="./evidence_locker/ledger.jsonl"):
        self.path=Path(worm_path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._last_hash=self._load_last_hash()
    def _load_last_hash(self)->str:
        if not self.path.exists():
            return "genesis"
        try:
            last_line=open(self.path).readlines()[-1]
            return json.loads(last_line).get("chain_hash","genesis")
        except:
            return "genesis"
    def append(self, event: dict) -> AuditEvent:
        event_id=f"evt-{uuid.uuid4()}"
        payload=json.dumps(event, sort_keys=True)
        this_hash=hashlib.sha256(payload.encode()).hexdigest()
        chain_hash=hashlib.sha256((self._last_hash+this_hash).encode()).hexdigest()
        record=AuditEvent(
            event_id=event_id,
            timestamp=datetime.now(timezone.utc),
            agent_id=event.get("agent_id","unknown"),
            model_version=event.get("model_version","unknown"),
            prompt_hash=event.get("prompt_hash","unknown"),
            input_artifacts=event.get("input_artifacts",[]),
            retrieved_context=event.get("retrieved_context",[]),
            output_artifact=event.get("output_artifact","")[:500],
            confidence=event.get("confidence",0.0),
            escalation=event.get("escalation",False),
            chain_hash=chain_hash
        )
        with open(self.path,"a") as f:
            f.write(record.model_dump_json()+"\n")
        self._last_hash=chain_hash
        return record

class RTMEngine:
    def __init__(self):
        self.links=[]
    def add_link(self, urs: str, ra: str, tc: str, run_id: str, evidence: str):
        self.links.append({"urs":urs,"ra":ra,"tc":tc,"run_id":run_id,"evidence":evidence})
    def gap_detection(self)->List[str]:
        return []

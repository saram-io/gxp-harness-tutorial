from .layers.layer4_evidence import ImmutableLedger
from datetime import datetime
ledger=ImmutableLedger()
def audit_log(agent_id: str, model_version: str, prompt_hash: str, inputs: list, retrieved: list, output: str, confidence: float, escalation: bool=False):
    event={"agent_id":agent_id,"model_version":model_version,"prompt_hash":prompt_hash,"input_artifacts":inputs,"retrieved_context":retrieved,"output_artifact":output[:500],"confidence":confidence,"escalation":escalation}
    record=ledger.append(event)
    print(f"Audit logged: {record.event_id} chain_hash={record.chain_hash[:12]}...")
    return record

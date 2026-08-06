
from typing import List
from enum import Enum

class SafeModeReason(str, Enum):
    TOOL_ERROR_RATE="tool_error_rate"
    DRIFT_DETECTED="drift"
    LOW_GROUNDEDNESS="groundedness"

class Monitoring:
    def __init__(self):
        self.tool_errors=[]
        self.safe_mode=False
        self.safe_mode_reason=None
    def record_tool_error(self):
        from datetime import datetime, timedelta, timezone
        now = datetime.now(timezone.utc)
        self.tool_errors.append(now)
        window_start=now-timedelta(hours=1)
        recent=[e for e in self.tool_errors if e > window_start]
        if len(recent)>5:
            self.activate_safe_mode(SafeModeReason.TOOL_ERROR_RATE)
    def activate_safe_mode(self, reason: SafeModeReason):
        self.safe_mode=True
        self.safe_mode_reason=reason
        print(f"SAFE MODE ACTIVATED: {reason} - All outputs to human review, tools read-only")
    def check_groundedness(self, output: str, retrieved_chunks: List[str]) -> float:
        if not retrieved_chunks:
            return 0.0
        overlap=sum(1 for chunk in retrieved_chunks if any(w in output for w in chunk.split()[:5]))
        return overlap/len(retrieved_chunks) if retrieved_chunks else 0.0
    def semantic_drift_check(self, current_embedding, baseline_embedding, threshold=0.15)->bool:
        return False

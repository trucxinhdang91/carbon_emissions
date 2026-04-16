from datetime import date
from typing import List, Optional

from pydantic import BaseModel, Field


class ProcessIssue(BaseModel):
    issue_id: str
    first_detected: date
    trigger_source: str
    severity: str
    problem_description: str
    repeated_count: int = 1
    root_cause: Optional[str] = None
    affected_steps: List[str] = Field(default_factory=list)
    proposed_fix: Optional[str] = None
    needs_prompt_update: bool = False
    needs_sop_update: bool = False
    final_decision: str = "OPEN"

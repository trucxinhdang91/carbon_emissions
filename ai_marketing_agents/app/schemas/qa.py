from typing import List, Optional

from pydantic import BaseModel, Field


class QARecord(BaseModel):
    qa_id: str
    linked_job_id: str
    job_type: str
    brief_fit_score: int
    brand_fit_score: int
    compliance_score: int
    funnel_fit_score: int
    publish_readiness: int
    severity: str
    issue_types: List[str] = Field(default_factory=list)
    fix_owner: Optional[str] = None
    status: str = "REVISE"
    learning_note: Optional[str] = None

    @staticmethod
    def calculate_publish_readiness(
        brief_fit_score: int,
        brand_fit_score: int,
        compliance_score: int,
        funnel_fit_score: int,
    ) -> int:
        return round((brief_fit_score + brand_fit_score + compliance_score + funnel_fit_score) / 4)

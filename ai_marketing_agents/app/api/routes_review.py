from pathlib import Path

from fastapi import APIRouter
from pydantic import BaseModel

from app.services.process_review import ProcessReviewService, open_process_issue
from app.services.qa_service import QAService

router = APIRouter(prefix="", tags=["review"])


class QAScoreInput(BaseModel):
    linked_job_id: str
    job_type: str
    brief_fit: int
    brand_fit: int
    compliance_fit: int
    funnel_fit: int
    issue_types: list[str] = []


class ProcessReviewInput(BaseModel):
    trigger_source: str
    description: str
    repeated_count: int
    root_cause: str = ""
    affected_steps: list[str] = []
    proposed_fix: str = ""
    compliance_fail_count: int = 0
    rework_rate_percent: int = 0


@router.post("/qa/score")
def score_qa(payload: QAScoreInput):
    base_dir = Path(__file__).resolve().parents[2]
    service = QAService.from_config(base_dir)
    return service.score_job(
        linked_job_id=payload.linked_job_id,
        job_type=payload.job_type,
        brief_fit=payload.brief_fit,
        brand_fit=payload.brand_fit,
        compliance_fit=payload.compliance_fit,
        funnel_fit=payload.funnel_fit,
        issue_types=payload.issue_types,
    )


@router.post("/process/review")
def process_review(payload: ProcessReviewInput):
    base_dir = Path(__file__).resolve().parents[2]
    service = ProcessReviewService.from_config(base_dir)
    should_open = service.should_open_issue(
        repeated_issue_count=payload.repeated_count,
        compliance_fail_count=payload.compliance_fail_count,
        rework_rate_percent=payload.rework_rate_percent,
    )
    if not should_open:
        return {"status": "NO_ALERT", "reason": "Below trigger thresholds"}

    return open_process_issue(
        trigger_source=payload.trigger_source,
        description=payload.description,
        repeated_count=payload.repeated_count,
        root_cause=payload.root_cause,
        affected_steps=payload.affected_steps,
        proposed_fix=payload.proposed_fix,
    )

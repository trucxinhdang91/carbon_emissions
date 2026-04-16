from __future__ import annotations

from pathlib import Path
from typing import Any

from app.schemas.qa import QARecord


def _default_thresholds() -> dict[str, Any]:
    return {
        "publish_readiness": {"ready": 85, "revise": 70, "stop": 0},
        "process_review_trigger": {"repeated_issue_count": 3, "compliance_fail_count": 2, "rework_rate_percent": 25},
    }


class QAService:
    def __init__(self, thresholds: dict[str, Any]):
        self.thresholds = thresholds

    @classmethod
    def from_config(cls, base_dir: Path) -> "QAService":
        _ = base_dir
        return cls(_default_thresholds())

    def score_job(
        self,
        linked_job_id: str,
        job_type: str,
        brief_fit: int,
        brand_fit: int,
        compliance_fit: int,
        funnel_fit: int,
        issue_types: list[str] | None = None,
    ) -> QARecord:
        publish = QARecord.calculate_publish_readiness(brief_fit, brand_fit, compliance_fit, funnel_fit)
        bands = self.thresholds.get("publish_readiness", {"ready": 85, "revise": 70})

        if publish >= bands.get("ready", 85):
            status, severity = "READY", "LOW"
        elif publish >= bands.get("revise", 70):
            status, severity = "REVISE", "MEDIUM"
        else:
            status, severity = "STOP", "HIGH"

        return QARecord(
            qa_id=f"QA-{linked_job_id}",
            linked_job_id=linked_job_id,
            job_type=job_type,
            brief_fit_score=brief_fit,
            brand_fit_score=brand_fit,
            compliance_score=compliance_fit,
            funnel_fit_score=funnel_fit,
            publish_readiness=publish,
            severity=severity,
            issue_types=issue_types or [],
            status=status,
        )

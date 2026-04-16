from __future__ import annotations

from datetime import date
from pathlib import Path

from app.schemas.process_issue import ProcessIssue


def _default_config() -> dict:
    return {"process_review_trigger": {"repeated_issue_count": 3, "compliance_fail_count": 2, "rework_rate_percent": 25}}


def open_process_issue(
    trigger_source: str,
    description: str,
    repeated_count: int,
    root_cause: str,
    affected_steps: list[str],
    proposed_fix: str,
) -> ProcessIssue:
    severity = "HIGH" if repeated_count >= 3 else "MEDIUM"
    return ProcessIssue(
        issue_id=f"PI-{date.today().isoformat()}",
        first_detected=date.today(),
        trigger_source=trigger_source,
        severity=severity,
        problem_description=description,
        repeated_count=repeated_count,
        root_cause=root_cause,
        affected_steps=affected_steps,
        proposed_fix=proposed_fix,
        needs_prompt_update=True,
        needs_sop_update=True,
    )


class ProcessReviewService:
    def __init__(self, config: dict):
        self.config = config.get("process_review_trigger", {})

    @classmethod
    def from_config(cls, base_dir: Path) -> "ProcessReviewService":
        _ = base_dir
        return cls(_default_config())

    def should_open_issue(self, repeated_issue_count: int, compliance_fail_count: int, rework_rate_percent: int) -> bool:
        return (
            repeated_issue_count >= self.config.get("repeated_issue_count", 3)
            or compliance_fail_count >= self.config.get("compliance_fail_count", 2)
            or rework_rate_percent >= self.config.get("rework_rate_percent", 25)
        )

from pathlib import Path

from app.services.process_review import ProcessReviewService, open_process_issue


BASE_DIR = Path(__file__).resolve().parents[1]


def test_process_review_triggers_when_repeated_count_high():
    svc = ProcessReviewService.from_config(BASE_DIR)
    assert svc.should_open_issue(repeated_issue_count=3, compliance_fail_count=0, rework_rate_percent=10)


def test_open_process_issue_payload():
    issue = open_process_issue(
        trigger_source="qa",
        description="Lỗi compliance lặp",
        repeated_count=4,
        root_cause="Thiếu checklist",
        affected_steps=["qa", "publish"],
        proposed_fix="Bổ sung SOP",
    )
    assert issue.severity == "HIGH"
    assert issue.needs_prompt_update is True
    assert issue.needs_sop_update is True

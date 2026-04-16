from pathlib import Path

from app.services.qa_service import QAService


BASE_DIR = Path(__file__).resolve().parents[1]


def test_publish_readiness_ready():
    qa = QAService.from_config(BASE_DIR)
    record = qa.score_job("JOB-1", "content", 90, 88, 92, 86)
    assert record.publish_readiness >= 85
    assert record.status == "READY"


def test_publish_readiness_stop():
    qa = QAService.from_config(BASE_DIR)
    record = qa.score_job("JOB-2", "design", 50, 55, 60, 58)
    assert record.publish_readiness < 70
    assert record.status == "STOP"

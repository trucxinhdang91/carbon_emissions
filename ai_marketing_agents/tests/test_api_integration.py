import json
from pathlib import Path

from fastapi import TestClient

from app.main import app


BASE_DIR = Path(__file__).resolve().parents[1]
SAMPLES_DIR = BASE_DIR / "samples"


def _load(name: str) -> dict:
    with open(SAMPLES_DIR / name, "r", encoding="utf-8") as f:
        return json.load(f)


def test_health_endpoint():
    client = TestClient(app)
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json()["status"] == "ok"


def test_intake_endpoint():
    client = TestClient(app)
    resp = client.post("/intake", json=_load("intake.json"))
    assert resp.status_code == 200
    data = resp.json()
    assert data["need_clarification"] is False
    assert "hub" in data["assigned_agents"]


def test_brief_and_job_endpoints():
    client = TestClient(app)

    brief_resp = client.post("/brief/build", json=_load("brief_build.json"))
    assert brief_resp.status_code == 200
    brief_data = brief_resp.json()
    assert brief_data["brief_id"].startswith("BRIEF-")

    content_resp = client.post("/content/task-sheet", json=_load("content_task_sheet.json"))
    assert content_resp.status_code == 200
    assert "deliverables" in content_resp.json()

    design_resp = client.post("/design/spec-sheet", json=_load("design_spec_sheet.json"))
    assert design_resp.status_code == 200
    assert "asset_list" in design_resp.json()


def test_qa_knowledge_process_endpoints():
    client = TestClient(app)

    qa_resp = client.post("/qa/score", json=_load("qa_score.json"))
    assert qa_resp.status_code == 200
    qa_data = qa_resp.json()
    assert qa_data["publish_readiness"] >= 85
    assert qa_data["status"] == "READY"

    kb_resp = client.post("/knowledge/submit", json=_load("knowledge_submit.json"))
    assert kb_resp.status_code == 200
    assert kb_resp.json()["status"] in {"PUBLISHED_TO_KB", "PENDING_HUMAN_APPROVAL", "CONFLICT_FOUND"}

    pr_resp = client.post("/process/review", json=_load("process_review.json"))
    assert pr_resp.status_code == 200
    pr_data = pr_resp.json()
    assert pr_data.get("severity") == "HIGH"

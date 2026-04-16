from datetime import date
from pathlib import Path

from app.schemas.intake import IntakeRequest
from app.services.routing import load_routing_rules, needs_clarification, route_by_content_design, select_agents


BASE_DIR = Path(__file__).resolve().parents[1]


def _sample_intake(**kwargs):
    data = {
        "request_id": "REQ-1",
        "request_name": "Kế hoạch lead tháng 5",
        "request_source": "internal",
        "service_product": ["LASIK"],
        "objective": "Lead",
        "funnel_stage": "MOFU",
        "channels": ["Facebook", "Website"],
        "deadline_draft": date(2026, 5, 1),
        "deadline_final": date(2026, 5, 5),
        "priority": "HIGH",
        "risk_level": "MEDIUM",
    }
    data.update(kwargs)
    return IntakeRequest(**data)


def test_needs_clarification_true_when_missing_required():
    req = _sample_intake(objective="")
    assert needs_clarification(req) is True


def test_select_agents_and_maps():
    req = _sample_intake()
    rules = load_routing_rules(BASE_DIR)
    agents = select_agents(req, rules=rules)
    assert "hub" in agents
    assert "content" in agents
    assert "designer" in agents
    assert "assistant" in agents

    secondary = route_by_content_design("SEO Article", "Banner Ad", rules)
    assert secondary == ["content", "designer"]

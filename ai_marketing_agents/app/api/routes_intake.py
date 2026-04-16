from pathlib import Path

from fastapi import APIRouter

from app.agents.hub_agent import HubAgent
from app.schemas.intake import IntakeRequest
from app.services.routing import load_routing_rules

router = APIRouter(prefix="/intake", tags=["intake"])


@router.post("")
def intake(payload: IntakeRequest):
    rules = load_routing_rules(Path(__file__).resolve().parents[2])
    result = HubAgent().intake(payload, rules=rules)
    return {
        "need_clarification": result["status"] == "NEED_CLARIFICATION",
        "assigned_agents": result.get("assigned_agents", []),
        "suggested_questions": result.get("questions", []),
    }

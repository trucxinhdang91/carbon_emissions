from __future__ import annotations

from pathlib import Path
from typing import Any

from app.schemas.intake import IntakeRequest


def _default_routing_rules() -> dict[str, Any]:
    return {
        "objective_to_agent": {
            "Brand": ["hub", "content", "designer", "assistant"],
            "Lead": ["hub", "content", "designer", "assistant"],
            "Booking": ["hub", "content", "designer", "assistant"],
            "SEO Traffic": ["hub", "content", "assistant"],
            "Retention": ["hub", "content", "assistant"],
        },
        "content_type_map": {
            "SEO Article": "content",
            "Social Post": "content",
            "Reel Script": "content",
            "TikTok Script": "content",
            "TVC Script": "content",
            "Ads Copy": "content",
            "Landing Page Copy": "content",
        },
        "design_type_map": {
            "Social Static": "designer",
            "Carousel": "designer",
            "Banner Ad": "designer",
            "Landing Page Section": "designer",
            "Brochure": "designer",
            "Standee": "designer",
            "Storyboard Frame": "designer",
        },
    }


def needs_clarification(req: IntakeRequest) -> bool:
    required = [
        req.request_name,
        req.objective,
        req.funnel_stage,
        req.channels,
        req.priority,
        req.risk_level,
    ]
    return any(v in [None, "", []] for v in required)


def select_agents(req: IntakeRequest, rules: dict[str, Any] | None = None) -> list[str]:
    agents = ["hub", "assistant"]

    objective = req.objective
    if rules:
        objective_to_agent = rules.get("objective_to_agent", {})
        agents.extend(objective_to_agent.get(objective, []))
    elif objective in ["Brand", "Lead", "Booking", "SEO Traffic", "Retention", "Conversion"]:
        agents.append("content")

    design_channels = {"Facebook", "TikTok", "Instagram", "YouTube", "Offline", "Google Ads", "Website"}
    if set(req.channels).intersection(design_channels):
        agents.append("designer")

    return sorted(set(agents))


def route_by_content_design(content_type: str | None, design_type: str | None, rules: dict[str, Any]) -> list[str]:
    assigned: list[str] = []
    if content_type:
        agent = rules.get("content_type_map", {}).get(content_type)
        if agent:
            assigned.append(agent)
    if design_type:
        agent = rules.get("design_type_map", {}).get(design_type)
        if agent:
            assigned.append(agent)
    return sorted(set(assigned))


def load_routing_rules(base_dir: Path) -> dict[str, Any]:
    _ = base_dir
    return _default_routing_rules()

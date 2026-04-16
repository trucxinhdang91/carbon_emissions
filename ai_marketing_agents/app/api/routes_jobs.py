from fastapi import APIRouter

from app.agents.content_agent import ContentAgent
from app.agents.designer_agent import DesignerAgent
from app.agents.hub_agent import HubAgent
from app.schemas.brief import MasterBriefPacket
from app.schemas.intake import IntakeRequest

router = APIRouter(prefix="", tags=["jobs"])


@router.post("/brief/build")
def build_brief(req: IntakeRequest):
    return HubAgent().build_brief(req)


@router.post("/content/task-sheet")
def content_task_sheet(brief: MasterBriefPacket):
    return ContentAgent().generate_task_sheet(brief)


@router.post("/design/spec-sheet")
def design_spec_sheet(brief: MasterBriefPacket):
    return DesignerAgent().generate_design_spec(brief)

from typing import List, Optional

from pydantic import BaseModel, Field


class ContentJob(BaseModel):
    job_id: str
    brief_id: str
    job_name: str
    content_type: str
    channels: List[str]
    objective: str
    funnel: str
    audience: str
    hook_direction: Optional[str] = None
    cta: Optional[str] = None
    ai_status: str = "NEW"


class DesignJob(BaseModel):
    job_id: str
    linked_content_job_id: Optional[str] = None
    asset_type: str
    platform: List[str]
    size_format: str
    visual_priority: str
    art_direction: Optional[str] = None
    sensitive_visual: bool = False
    design_status: str = "NEW"


class RouteRequest(BaseModel):
    objective: str
    channels: List[str] = Field(default_factory=list)
    content_type: Optional[str] = None
    design_type: Optional[str] = None

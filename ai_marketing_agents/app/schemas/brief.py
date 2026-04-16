from typing import List, Optional

from pydantic import BaseModel, Field


class MasterBriefPacket(BaseModel):
    brief_id: str
    request_id: str
    business_objective: str
    marketing_objective: str
    audience: str
    funnel_stage: str
    primary_channel: str
    secondary_channels: List[str] = Field(default_factory=list)
    key_message: str
    supporting_messages: List[str] = Field(default_factory=list)
    cta: str
    must_use: List[str] = Field(default_factory=list)
    must_avoid: List[str] = Field(default_factory=list)
    approved_claims: List[str] = Field(default_factory=list)
    proof_needed: List[str] = Field(default_factory=list)
    brand_guideline_version: Optional[str] = None
    content_direction_version: Optional[str] = None
    art_direction_version: Optional[str] = None
    ai_route: List[str] = Field(default_factory=list)
    risk_notes: Optional[str] = None

from datetime import date
from typing import List, Optional

from pydantic import BaseModel, Field


class IntakeRequest(BaseModel):
    request_id: str
    request_name: str
    request_source: str
    service_product: List[str]
    objective: str
    funnel_stage: str
    channels: List[str]
    deadline_draft: Optional[date] = None
    deadline_final: Optional[date] = None
    priority: str
    risk_level: str
    medical_sensitive: bool = False
    human_owner: Optional[str] = None
    attached_assets: List[str] = Field(default_factory=list)
    notes: Optional[str] = None

from datetime import date
from typing import List, Optional

from pydantic import BaseModel, Field


class KnowledgeEntry(BaseModel):
    kb_id: str
    entry_name: str
    category: str
    subcategory: Optional[str] = None
    version: str
    effective_date: date
    status: str
    confidence_level: str
    requires_medical_approval: bool = False
    supersedes_previous: bool = False
    previous_id: Optional[str] = None
    tags: List[str] = Field(default_factory=list)
    file_url: Optional[str] = None
    summary: Optional[str] = None
    key_rules: List[str] = Field(default_factory=list)
    usage_scope: Optional[str] = None

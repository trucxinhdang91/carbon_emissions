from fastapi import APIRouter

from app.schemas.knowledge import KnowledgeEntry
from app.services.knowledge_service import KnowledgeService

router = APIRouter(prefix="/knowledge", tags=["knowledge"])
_store: list[KnowledgeEntry] = []


@router.post("/submit")
def submit_knowledge(entry: KnowledgeEntry):
    svc = KnowledgeService()
    result = svc.submit_open_source(entry, _store)
    if result["status"] == "PUBLISHED_TO_KB":
        _store.append(entry.model_copy(update={"status": "PUBLISHED_TO_KB"}))
    return result

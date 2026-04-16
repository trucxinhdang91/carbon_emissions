from app.schemas.knowledge import KnowledgeEntry


class PolicyWatchService:
    """Guardrail: không cho agent tự apply rule mới nếu chưa human-approved."""

    @staticmethod
    def can_apply(entry: KnowledgeEntry) -> bool:
        if entry.requires_medical_approval:
            return entry.status == "PUBLISHED_TO_KB"
        return entry.status in {"APPROVED", "PUBLISHED_TO_KB"}

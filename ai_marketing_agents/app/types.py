from enum import StrEnum


class AgentName(StrEnum):
    HUB = "hub"
    CONTENT = "content"
    DESIGNER = "designer"
    ASSISTANT = "assistant"


class KnowledgeStatus(StrEnum):
    NEW = "NEW"
    NEED_CLARIFICATION = "NEED_CLARIFICATION"
    UNDER_REVIEW = "UNDER_REVIEW"
    CONFLICT_FOUND = "CONFLICT_FOUND"
    PENDING_HUMAN_APPROVAL = "PENDING_HUMAN_APPROVAL"
    APPROVED = "APPROVED"
    PUBLISHED_TO_KB = "PUBLISHED_TO_KB"

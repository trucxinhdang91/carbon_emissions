from __future__ import annotations

from app.schemas.knowledge import KnowledgeEntry


class KnowledgeService:
    def validate_submission(self, entry: KnowledgeEntry) -> dict:
        issues = []
        if not entry.entry_name:
            issues.append("Thiếu tên tài liệu")
        if not entry.version:
            issues.append("Thiếu version")
        if not entry.effective_date:
            issues.append("Thiếu ngày hiệu lực")
        if entry.requires_medical_approval and entry.status not in {"APPROVED", "PUBLISHED_TO_KB"}:
            issues.append("Tài liệu y khoa chưa được approved")
        return {"valid": len(issues) == 0, "issues": issues}

    def detect_conflict(self, new_entry: KnowledgeEntry, existing_entries: list[KnowledgeEntry]) -> list[str]:
        conflicts: list[str] = []
        for old in existing_entries:
            same_scope = old.usage_scope == new_entry.usage_scope
            approved = old.status in {"APPROVED", "PUBLISHED_TO_KB"}
            if old.category == new_entry.category and approved and same_scope:
                if old.version != new_entry.version:
                    conflicts.append(f"Conflict with {old.kb_id}")
        return conflicts

    def submit_open_source(self, new_entry: KnowledgeEntry, existing_entries: list[KnowledgeEntry]) -> dict:
        validation = self.validate_submission(new_entry)
        if not validation["valid"]:
            return {"status": "NEED_CLARIFICATION", "issues": validation["issues"]}

        conflicts = self.detect_conflict(new_entry, existing_entries)
        if conflicts:
            return {"status": "CONFLICT_FOUND", "issues": conflicts}

        if new_entry.requires_medical_approval or new_entry.status != "APPROVED":
            return {
                "status": "PENDING_HUMAN_APPROVAL",
                "issues": ["Chưa được phép publish tự động khi chưa human-approved."],
            }

        return {"status": "PUBLISHED_TO_KB", "issues": []}

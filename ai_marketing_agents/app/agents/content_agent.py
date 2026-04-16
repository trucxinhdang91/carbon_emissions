from app.schemas.brief import MasterBriefPacket


class ContentAgent:
    def generate_task_sheet(self, brief: MasterBriefPacket) -> dict:
        return {
            "brief_id": brief.brief_id,
            "objective": brief.marketing_objective,
            "funnel_stage": brief.funnel_stage,
            "primary_channel": brief.primary_channel,
            "deliverables": self._deliverables_by_channel(brief.primary_channel),
            "questions": self.reverse_questions(brief),
            "design_handoff": [
                "Visual priority",
                "Key headline",
                "CTA placement",
                "Mandatory disclaimer if needed",
            ],
        }

    def reverse_questions(self, brief: MasterBriefPacket) -> list[str]:
        questions = []
        if not brief.audience or brief.audience == "TODO":
            questions.append("Tệp khách hàng mục tiêu cụ thể là ai?")
        if not brief.cta or brief.cta == "TODO":
            questions.append("CTA cuối cùng mong muốn là gì?")
        if not brief.approved_claims:
            questions.append("Có claim nào đã được duyệt để dùng không?")
        return questions

    def _deliverables_by_channel(self, channel: str) -> list[str]:
        mapping = {
            "Website": ["SEO brief", "Landing page copy", "CTA blocks"],
            "Facebook": ["Post angle", "Caption draft", "Ads copy set"],
            "TikTok": ["Hook list", "Script draft", "Shot direction"],
            "Google Ads": ["Headline set", "Description set", "LP message"],
        }
        return mapping.get(channel, ["General content task sheet"])

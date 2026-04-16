from app.schemas.brief import MasterBriefPacket


class DesignerAgent:
    def generate_design_spec(self, brief: MasterBriefPacket) -> dict:
        return {
            "brief_id": brief.brief_id,
            "asset_list": self._asset_list(brief.primary_channel),
            "required_inputs": [
                "Approved copy",
                "Brand guideline version",
                "Art direction",
                "Image source / stock / shoot plan",
            ],
            "questions": self.reverse_questions(brief),
            "handoff_checklist": [
                "Correct size",
                "Safezone",
                "Visual hierarchy",
                "Logo usage",
                "Medical disclaimer if needed",
            ],
        }

    def reverse_questions(self, brief: MasterBriefPacket) -> list[str]:
        return [
            "Asset này dùng online hay offline?",
            "Kích thước / format cuối là gì?",
            "Nội dung ưu tiên nhất trên layout là gì?",
            "Có ảnh thật bác sĩ/bệnh nhân không?",
            "Có giới hạn visual y khoa nào cần tránh không?",
        ]

    def _asset_list(self, channel: str) -> list[str]:
        mapping = {
            "Facebook": ["Static post", "Carousel", "Cover banner"],
            "TikTok": ["Cover", "Storyboard frame", "Subtitle style"],
            "Website": ["Hero banner", "Section visual", "CTA block"],
            "Offline": ["Standee", "Brochure", "Backdrop"],
        }
        return mapping.get(channel, ["Generic marketing asset"])

from app.schemas.brief import MasterBriefPacket
from app.schemas.intake import IntakeRequest
from app.services.routing import needs_clarification, select_agents


class HubAgent:
    def intake(self, req: IntakeRequest, rules: dict | None = None) -> dict:
        if needs_clarification(req):
            return {"status": "NEED_CLARIFICATION", "questions": self.reverse_questions(req)}

        return {"status": "READY_FOR_BRIEF", "assigned_agents": select_agents(req, rules=rules)}

    def reverse_questions(self, req: IntakeRequest) -> list[str]:
        questions = []
        if not req.objective:
            questions.append("Mục tiêu chính của đầu việc này là gì?")
        if not req.channels:
            questions.append("Đầu ra sẽ dùng trên kênh nào?")
        if not req.funnel_stage:
            questions.append("Đầu việc này thuộc phễu nào?")
        if not req.deadline_final:
            questions.append("Deadline cuối là khi nào?")
        if req.medical_sensitive:
            questions.append("Có approved claim hoặc nguồn y khoa đã duyệt chưa?")
        return questions

    def build_brief(self, req: IntakeRequest) -> MasterBriefPacket:
        return MasterBriefPacket(
            brief_id=f"BRIEF-{req.request_id}",
            request_id=req.request_id,
            business_objective=req.objective,
            marketing_objective=req.objective,
            audience="TODO",
            funnel_stage=req.funnel_stage,
            primary_channel=req.channels[0],
            secondary_channels=req.channels[1:],
            key_message="TODO",
            cta="TODO",
            ai_route=select_agents(req),
            risk_notes=f"Risk: {req.risk_level}",
        )

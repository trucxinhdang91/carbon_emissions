from app.schemas.qa import QARecord


class AssistantMarketingAgent:
    def score_job(
        self,
        linked_job_id: str,
        job_type: str,
        brief_fit: int,
        brand_fit: int,
        compliance_fit: int,
        funnel_fit: int,
        issue_types: list[str],
    ) -> QARecord:
        publish = QARecord.calculate_publish_readiness(brief_fit, brand_fit, compliance_fit, funnel_fit)

        if publish >= 85:
            status, severity = "READY", "LOW"
        elif publish >= 70:
            status, severity = "REVISE", "MEDIUM"
        else:
            status, severity = "STOP", "HIGH"

        return QARecord(
            qa_id=f"QA-{linked_job_id}",
            linked_job_id=linked_job_id,
            job_type=job_type,
            brief_fit_score=brief_fit,
            brand_fit_score=brand_fit,
            compliance_score=compliance_fit,
            funnel_fit_score=funnel_fit,
            publish_readiness=publish,
            severity=severity,
            issue_types=issue_types,
            status=status,
        )

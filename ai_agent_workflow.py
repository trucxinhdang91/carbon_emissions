#!/usr/bin/env python3
"""
AI Agent quản lý workflow công việc (1 file, không phụ thuộc thư viện ngoài).

Mục tiêu:
- Nhận dữ liệu task (JSON) từ file hoặc stdin.
- Phân tích yêu cầu và sản phẩm bàn giao (chủ yếu văn bản).
- Xuất yêu cầu chỉnh sửa cụ thể.
- Xác nhận trạng thái hoàn thành/chưa hoàn thành theo checklist.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from dataclasses import dataclass
from typing import Any, Dict, List, Tuple


AMBIGUOUS_PATTERNS = [
    r"\bvv\b",
    r"v\.?v\.?",
    r"\.{3,}",
    r"\bkiểu như\b",
    r"\bcó thể\b",
    r"\bnói chung\b",
]

ACTION_VERBS = {
    "xây dựng",
    "triển khai",
    "đo lường",
    "tối ưu",
    "phân tích",
    "đánh giá",
    "đề xuất",
    "thực hiện",
    "xác nhận",
    "hoàn thành",
}


@dataclass
class RequirementResult:
    requirement_id: str
    passed: bool
    score: float
    reasons: List[str]
    suggested_adjustments: List[str]


def normalize_text(text: str) -> str:
    text = text.lower().strip()
    text = unicodedata.normalize("NFKC", text)
    text = re.sub(r"\s+", " ", text)
    return text


def unaccent(text: str) -> str:
    decomposed = unicodedata.normalize("NFD", text)
    no_marks = "".join(ch for ch in decomposed if unicodedata.category(ch) != "Mn")
    return unicodedata.normalize("NFC", no_marks)


def word_count(text: str) -> int:
    return len(re.findall(r"\b\w+\b", text, flags=re.UNICODE))


def keyword_coverage(content: str, keywords: List[str]) -> Tuple[float, List[str]]:
    if not keywords:
        return 1.0, []
    norm_content = unaccent(normalize_text(content))
    missing = []
    found = 0
    for kw in keywords:
        norm_kw = unaccent(normalize_text(kw))
        if norm_kw in norm_content:
            found += 1
        else:
            missing.append(kw)
    return found / len(keywords), missing


def detect_ambiguity(text: str) -> List[str]:
    findings: List[str] = []
    for pattern in AMBIGUOUS_PATTERNS:
        if re.search(pattern, text, flags=re.IGNORECASE):
            findings.append(pattern)
    return findings


def action_verb_coverage(text: str) -> float:
    norm = unaccent(normalize_text(text))
    present = sum(1 for verb in ACTION_VERBS if unaccent(verb) in norm)
    return min(1.0, present / max(3, len(ACTION_VERBS) // 3))


def evaluate_requirement(req: Dict[str, Any], deliverables: List[Dict[str, Any]]) -> RequirementResult:
    req_id = str(req.get("id", "REQ"))
    description = str(req.get("description", "")).strip()
    keywords = req.get("mandatory_keywords", []) or []
    min_words = int(req.get("min_words", 0) or 0)

    text_pool = "\n".join(
        str(d.get("content", ""))
        for d in deliverables
        if str(d.get("type", "text")).lower() == "text"
    )

    reasons: List[str] = []
    adjustments: List[str] = []
    score_parts: List[float] = []

    if not text_pool.strip():
        reasons.append("Không có deliverable dạng text để đánh giá.")
        adjustments.append("Bổ sung ít nhất 1 deliverable text có nội dung đầy đủ.")
        return RequirementResult(req_id, False, 0.0, reasons, adjustments)

    coverage, missing = keyword_coverage(text_pool, keywords)
    score_parts.append(coverage)
    if missing:
        reasons.append(f"Thiếu từ khóa bắt buộc: {', '.join(missing)}")
        adjustments.append("Bổ sung các từ khóa bắt buộc theo đúng ngữ cảnh yêu cầu.")

    wc = word_count(text_pool)
    if min_words > 0:
        length_score = min(1.0, wc / min_words)
        score_parts.append(length_score)
        if wc < min_words:
            reasons.append(f"Số từ hiện tại {wc} < tối thiểu {min_words}.")
            adjustments.append(f"Mở rộng nội dung thêm ít nhất {min_words - wc} từ.")
    else:
        score_parts.append(1.0)

    ambiguity = detect_ambiguity(text_pool)
    ambiguity_score = 0.5 if ambiguity else 1.0
    score_parts.append(ambiguity_score)
    if ambiguity:
        reasons.append("Nội dung có cụm từ mơ hồ (vv, ..., có thể, nói chung...).")
        adjustments.append("Viết lại câu theo dạng hành động cụ thể + chỉ số đo lường.")

    verb_score = action_verb_coverage(text_pool)
    score_parts.append(verb_score)
    if verb_score < 0.6:
        reasons.append("Nội dung còn thiếu động từ hành động rõ ràng.")
        adjustments.append("Bổ sung động từ hành động: triển khai, đo lường, tối ưu, đánh giá...")

    desc_terms = re.findall(r"\w+", description)[:8]
    desc_cov, _ = keyword_coverage(text_pool, desc_terms)
    score_parts.append(desc_cov)
    if desc_cov < 0.35 and description:
        reasons.append("Nội dung chưa bám sát mô tả yêu cầu gốc.")
        adjustments.append("Map từng ý trong mô tả requirement vào nội dung đã nộp.")

    score = sum(score_parts) / len(score_parts)
    passed = score >= 0.75 and not missing and (min_words == 0 or wc >= min_words)
    if passed:
        reasons.append("Yêu cầu đạt mức chấp nhận theo tiêu chí hiện tại.")

    return RequirementResult(req_id, passed, round(score, 3), reasons, adjustments)


def evaluate_deliverable_completeness(deliverables: List[Dict[str, Any]]) -> Tuple[float, List[str]]:
    if not deliverables:
        return 0.0, ["Chưa có deliverable nào được nộp."]

    notes: List[str] = []
    valid = 0
    for d in deliverables:
        d_id = d.get("id", "UNKNOWN")
        d_type = str(d.get("type", "")).lower()
        content = str(d.get("content", "")).strip()

        if d_type == "text":
            if content and word_count(content) >= 20:
                valid += 1
            else:
                notes.append(f"Deliverable {d_id}: text quá ngắn hoặc trống (<20 từ).")
        else:
            if str(d.get("title", "")).strip() or content:
                valid += 1
            else:
                notes.append(f"Deliverable {d_id}: thiếu title/link mô tả nội dung.")

    return valid / len(deliverables), notes


def build_report(payload: Dict[str, Any]) -> Dict[str, Any]:
    task_id = payload.get("task_id", "UNKNOWN")
    requirements = payload.get("requirements", []) or []
    deliverables = payload.get("deliverables", []) or []
    threshold = float(payload.get("approval_threshold", 0.8))

    req_results = [evaluate_requirement(req, deliverables) for req in requirements]
    req_pass_rate = (
        sum(1 for r in req_results if r.passed) / len(req_results) if req_results else 0.0
    )

    deliverable_score, deliverable_notes = evaluate_deliverable_completeness(deliverables)
    overall_score = round((req_pass_rate * 0.65) + (deliverable_score * 0.35), 3)

    adjustments: List[str] = []
    for r in req_results:
        adjustments.extend(r.suggested_adjustments)
    adjustments.extend(deliverable_notes)

    status = "COMPLETED" if overall_score >= threshold else "NEEDS_REVISION"
    confirmation = (
        "ĐÃ HOÀN THÀNH: đạt ngưỡng duyệt theo checklist hiện tại."
        if status == "COMPLETED"
        else "CHƯA HOÀN THÀNH: cần chỉnh sửa theo danh sách yêu cầu điều chỉnh."
    )

    return {
        "task_id": task_id,
        "status": status,
        "overall_score": overall_score,
        "approval_threshold": threshold,
        "completion_confirmation": confirmation,
        "requirements_analysis": [
            {
                "requirement_id": r.requirement_id,
                "passed": r.passed,
                "score": r.score,
                "reasons": r.reasons,
                "suggested_adjustments": r.suggested_adjustments,
            }
            for r in req_results
        ],
        "deliverable_completeness": {
            "score": round(deliverable_score, 3),
            "notes": deliverable_notes,
        },
        "adjustment_requests": sorted(set(adjustments)),
        "meta": {
            "requirements_total": len(requirements),
            "requirements_passed": sum(1 for r in req_results if r.passed),
            "deliverables_total": len(deliverables),
        },
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "AI Agent workflow evaluator: input dữ liệu task và xuất đánh giá "
            "hoàn thành/chưa hoàn thành."
        )
    )
    parser.add_argument("--input", "-i", default="", help="JSON input file; mặc định đọc STDIN.")
    parser.add_argument("--pretty", action="store_true", help="In JSON đẹp (indent=2).")
    return parser.parse_args()


def load_payload(input_path: str) -> Dict[str, Any]:
    raw = ""
    if input_path:
        with open(input_path, "r", encoding="utf-8") as f:
            raw = f.read()
    else:
        raw = sys.stdin.read()

    if not raw.strip():
        raise ValueError("Không nhận được JSON input. Hãy dùng --input hoặc pipe dữ liệu.")

    return json.loads(raw)


def main() -> int:
    args = parse_args()
    try:
        payload = load_payload(args.input)
        report = build_report(payload)
        print(json.dumps(report, ensure_ascii=False, indent=2 if args.pretty else None))
        return 0
    except json.JSONDecodeError as exc:
        print(f"JSON không hợp lệ: {exc}", file=sys.stderr)
        return 2
    except Exception as exc:  # noqa: BLE001
        print(f"Lỗi xử lý: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

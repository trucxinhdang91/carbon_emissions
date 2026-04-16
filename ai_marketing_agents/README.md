# AI Marketing Agents - American Eye Center

Hệ multi-agent cho Digital Marketing nội bộ ngành nhãn khoa, gồm:
- Hub Agent
- Content Creator Agent
- Designer Agent
- Assistant Marketing Agent

## Tính năng
- Intake pipeline + reverse questioning khi thiếu brief
- Knowledge ingest từ source mở + conflict detection theo version
- Job routing theo objective/channel/content type
- QA scoring + publish readiness
- Process review khi lỗi lặp
- Mapping mẫu với Notion / Google Sheets
- Chặn agent tự áp dụng rule mới nếu chưa human approved

## Run
```bash
uvicorn app.main:app --reload
```

## Test
```bash
pytest -q
```

## Sample payloads (ready to use)
Các payload thực tế nằm trong thư mục `samples/`:
- `intake.json`
- `brief_build.json`
- `content_task_sheet.json`
- `design_spec_sheet.json`
- `qa_score.json`
- `knowledge_submit.json`
- `process_review.json`

Ví dụ gọi endpoint:
```bash
curl -X POST http://localhost:8000/intake \
  -H "Content-Type: application/json" \
  -d @samples/intake.json
```

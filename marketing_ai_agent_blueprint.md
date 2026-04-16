# Blueprint: Bộ AI Agent quản lý workflow cho phòng Marketing

## 1) Mục tiêu hệ thống
Thiết kế một **hệ điều hành Marketing có AI theo vai trò** (role-based multi-agent), trong đó mỗi layer tương ứng một “nhân sự ảo” có:
- Nhiệm vụ rõ ràng.
- KPI/đầu ra đo được.
- Bộ kỹ năng chuyên biệt (skills, prompt packs, template).
- Cơ chế phối hợp và bàn giao liên phòng.

> Nguyên tắc: AI không thay quyết định quản trị; AI xử lý phân tích, soạn thảo, chuẩn hóa và tăng tốc thực thi.

---

## 2) Kiến trúc tổ chức đề xuất (3 lớp)

### Layer A — Leadership (1 agent)
#### A1. Marketing Leader Agent
**Vai trò người thật tương ứng:** Trưởng phòng/Head of Marketing  
**Nhiệm vụ chính:**
- Lập kế hoạch MKT 30/60/90 ngày.
- Chia ngân sách theo kênh/phễu.
- Chốt mục tiêu KPI tháng/quý.
- Duyệt brief và ưu tiên nguồn lực.

**Input:** mục tiêu doanh thu, biên lợi nhuận, sản phẩm, chân dung khách hàng, dữ liệu tháng trước.  
**Output:** strategic plan, budget plan, monthly priorities, leadership report.

**KPI của agent:**
- Tốc độ ra kế hoạch.
- Độ bám KPI doanh thu/CPA/ROAS.
- Tỷ lệ công việc đúng deadline cross-team.

---

### Layer B — Functional Managers (3 agents)

#### B1. Content Strategy Agent
**Nhiệm vụ:**
- Xây content pillars, lịch nội dung tuần/tháng.
- Viết brief UGC/KOC/creator.
- Điều phối sản xuất script/caption.

**KPI:** reach tự nhiên, tần suất đăng đều, tỷ lệ hook giữ người xem.

#### B2. Performance Agent
**Nhiệm vụ:**
- Lập cấu trúc campaign Meta/TikTok.
- Viết và test ad copy theo tầng phễu.
- Đánh giá hiệu suất, đề xuất tối ưu ngân sách.

**KPI:** CPM, CTR, CPC, cost/lead, cost/booking, ROAS.

#### B3. Brand & CRM Operations Agent
**Nhiệm vụ:**
- Chuẩn nhận diện và guideline triển khai.
- Quản trị chatbot/inbox (Manychat, Zalo OA, email).
- Chuỗi chăm sóc lead và tái mua.

**KPI:** SLA phản hồi, tỉ lệ chốt đơn inbox, tỉ lệ khách quay lại.

---

### Layer C — Execution Specialists (6 agents)

#### C1. Script & Caption Agent
Viết 2–3 phiên bản script + caption theo từng mục tiêu (TOFU/MOFU/BOFU).

#### C2. Creative Design Agent
Tạo concept visual, guideline layout, brief cho Canva/Figma/designer.

#### C3. Video Editing Agent
Chuẩn hóa shotlist, hook 3 giây, cutdown 15/30/45s, CTA cuối video.

#### C4. Data Analyst Agent
Chuẩn hóa dashboard, phát hiện điểm rơi KPI, báo cáo insight tuần/tháng.

#### C5. CRM Automation Agent
Thiết kế flow chatbot + automation broadcast/email theo hành vi.

#### C6. QA & Governance Agent
Kiểm soát chất lượng output (đúng brand voice, đúng policy ads, đúng format).

---

## 3) Luồng vận hành chuẩn theo tháng (Operating Rhythm)

### Giai đoạn 1: Đầu tháng — Strategic setup
1. Marketing Leader Agent thu thập dữ liệu tháng trước.
2. Performance Agent tạo phân tích kênh + đề xuất ngân sách.
3. Content Strategy Agent đề xuất lịch nội dung và trục thông điệp.
4. Leader duyệt và chốt OKR/KPI.

### Giai đoạn 2: Tuần 1–3 — Production & Optimization loop
1. Content Strategy Agent tạo task list cho Script/Creative/Video.
2. Performance Agent launch test A/B.
3. Data Analyst Agent cập nhật dashboard hàng ngày/tuần.
4. CRM Agent nuôi dưỡng lead và phản hồi inbox.
5. QA Agent kiểm tra chất lượng trước khi publish/scale.

### Giai đoạn 3: Cuối tháng — Review & Next plan
1. Data Analyst Agent tổng hợp báo cáo.
2. Performance Agent phân tích nguyên nhân tăng/giảm.
3. Leader Agent tạo báo cáo điều hành và kế hoạch tháng sau.

---

## 4) RACI rút gọn (ai làm gì)

| Mảng công việc | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Kế hoạch tháng | Marketing Leader Agent | Head of Marketing (người thật) | Performance, Content | Toàn team |
| Lịch nội dung | Content Strategy Agent | Content Lead (người thật) | Brand, Performance | Team sản xuất |
| Vận hành ads | Performance Agent | Performance Lead (người thật) | Data Analyst | Leader |
| CRM/Inbox | CRM Automation Agent | Ops/CS Lead (người thật) | Brand Agent | Leader |
| Báo cáo tháng | Data Analyst Agent | Marketing Leader Agent | All managers | Ban lãnh đạo |

---

## 5) Bộ “skill pack” khởi tạo cho từng agent

Mỗi agent cần 5 thành phần:
1. **Role Card**: nhiệm vụ, phạm vi quyết định, KPI.
2. **Prompt Library**: 10–20 prompt mẫu theo tình huống.
3. **Template Output**: định dạng đầu ra cố định (brief, báo cáo, kế hoạch).
4. **Knowledge Base**: brand guideline, chân dung khách hàng, case cũ.
5. **Quality Checklist**: tiêu chí pass/fail trước khi bàn giao.

---

## 6) Chuẩn dữ liệu đầu vào bắt buộc

- Doanh thu mục tiêu theo tháng/quý.
- Ngân sách marketing theo kênh.
- Dữ liệu Ads Manager 60–90 ngày.
- CRM data: lead, booking, chuyển đổi, churn.
- Thư viện content đã chạy + kết quả.
- Brand guideline (tone, visual, key message, legal constraints).

> Nếu thiếu dữ liệu, hệ thống phải chuyển sang “chế độ giả định” và gắn nhãn rõ phần nào là ước lượng.

---

## 7) Giao thức phối hợp giữa các agent

### 7.1 Hand-off contract
Mỗi khi bàn giao, bắt buộc có:
- Mục tiêu task.
- Input đã dùng.
- Output + format.
- Hạn xử lý.
- KPI thành công.

### 7.2 Escalation rules
- Nếu KPI lệch >20% trong 7 ngày: Performance Agent mở cảnh báo đỏ cho Leader.
- Nếu tỉ lệ phản hồi CRM < SLA: CRM Agent đẩy ưu tiên cho Ops.
- Nếu nội dung bị từ chối quảng cáo >2 lần: QA Agent khóa publish và yêu cầu sửa brief.

---

## 8) Stack công cụ khuyến nghị

- **Orchestration:** n8n / Make / Zapier.
- **LLM layer:** Claude + GPT (tách vai trò phân tích và sáng tạo).
- **Task management:** Lark/Notion/ClickUp.
- **Data:** Google Sheets + Looker Studio + BigQuery (nếu scale).
- **CRM:** Manychat + Zalo OA + Brevo/HubSpot.
- **Creative:** Canva/Figma/CapCut/Premiere.

---

## 9) KPI tree chuẩn cho toàn hệ thống

### North-star
- Doanh thu thuần từ Marketing.

### Tầng hiệu suất
- ROAS, CPA/CPL, tỉ lệ chuyển đổi theo phễu.

### Tầng vận hành
- Tốc độ sản xuất nội dung, tỷ lệ đúng deadline, tỷ lệ lỗi quality.

### Tầng trải nghiệm khách hàng
- SLA phản hồi, CSAT/NPS, repeat purchase.

---

## 10) Lộ trình triển khai 30–60–90 ngày

### 0–30 ngày (Pilot)
- Chọn 1 sản phẩm + 2 kênh (ví dụ TikTok + Meta).
- Triển khai 4 agent cốt lõi: Leader, Content, Performance, Data.
- Dùng template và dashboard tối thiểu.

### 31–60 ngày (Scale team)
- Bổ sung CRM và QA agent.
- Chuẩn hóa prompt + checklist theo từng vai trò.
- Tự động hóa báo cáo tuần.

### 61–90 ngày (Optimization)
- Chạy phân bổ ngân sách theo scenario.
- Nâng cấp knowledge base từ dữ liệu nội bộ.
- Thiết lập governance (audit prompt, audit quality, log quyết định).

---

## 11) Mẫu phân rã công việc tuần (ví dụ)

### Thứ 2
- Leader Agent: chốt mục tiêu tuần.
- Performance Agent: báo cáo tuần trước + kế hoạch test.
- Content Agent: duyệt calendar.

### Thứ 3–5
- Script/Creative/Video Agents: sản xuất batch.
- Performance Agent: theo dõi và tinh chỉnh campaign.
- CRM Agent: xử lý phễu inbox/chăm sóc.

### Thứ 6
- Data Agent: weekly insight.
- Leader Agent: quyết định giữ/tắt/mở rộng.

---

## 12) Prompt khởi động nhanh (dùng ngay)

### 12.1 Prompt cho Marketing Leader Agent
"Bạn là Marketing Leader Agent. Mục tiêu doanh thu tháng là [X], ngân sách [Y], kênh [A/B].
Hãy xuất kế hoạch 4 tuần gồm:
1) Mục tiêu tuần,
2) Phân bổ ngân sách,
3) 5 ưu tiên hành động,
4) KPI cần theo dõi,
5) Rủi ro và phương án dự phòng.
Xuất dạng bảng + checklist triển khai."

### 12.2 Prompt cho Content Strategy Agent
"Bạn là Content Strategy Agent cho ngành [ngành].
Dựa trên chân dung khách hàng [mô tả], tạo lịch nội dung 4 tuần:
- 3 trụ cột nội dung,
- 20 ý tưởng post/video,
- phân bổ TOFU/MOFU/BOFU,
- CTA theo từng nhóm nội dung,
- chỉ số đánh giá từng nhóm."

### 12.3 Prompt cho Performance Agent
"Bạn là Performance Agent.
Từ dữ liệu campaign 30 ngày [đính kèm], hãy:
1) Chẩn đoán 3 nguyên nhân chính làm CPA tăng,
2) Đề xuất 5 hành động tối ưu theo mức ưu tiên,
3) Ước tính tác động KPI sau 7 ngày,
4) Đề xuất phân bổ lại ngân sách theo 3 kịch bản: thận trọng/cân bằng/tăng trưởng."

---

## 13) Cách bắt đầu thực tế với team của bạn

1. Chốt mô hình tổ chức: nhỏ (4 agent) hay đầy đủ (10 agent).
2. Chuẩn hóa dữ liệu đầu vào trong 1 thư mục dùng chung.
3. Viết Role Card + KPI cho từng agent.
4. Tạo bộ prompt v1 (mỗi agent 10 prompt).
5. Chạy thử 2 tuần, đo chênh lệch tốc độ và chất lượng.
6. Tối ưu vòng lặp và tự động hóa tác vụ lặp lại.

---

## 14) Gợi ý cấu hình theo quy mô doanh nghiệp

### SME (ngân sách nhỏ)
- Dùng 4 agent: Leader + Content + Performance + CRM.
- Ưu tiên tăng tốc sản xuất và chốt lead nhanh.

### Mid-size
- Dùng 7–8 agent, bổ sung Data + QA + Creative.
- Tách rõ quy trình kiểm soát chất lượng và dashboard.

### Scale-up
- Full 10+ agent, tích hợp sâu với CRM/CDP/warehouse.
- Governance và audit là bắt buộc.

---

## 15) Deliverables bạn nên có sau giai đoạn thiết kế

- Sơ đồ tổ chức agent (org chart).
- SOP workflow theo tuần/tháng.
- Bộ prompt library theo vai trò.
- Dashboard KPI hợp nhất.
- Bộ rule escalation và governance.

Nếu bạn muốn, bước tiếp theo mình có thể giúp bạn tạo luôn:
1) **Role Card chi tiết cho từng vị trí**,  
2) **Prompt library 50 mẫu**,  
3) **SOP vận hành 1 chiến dịch từ A→Z**,  
4) **Bộ KPI dashboard mẫu trên Google Sheets/Looker**.

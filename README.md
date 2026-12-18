# Designing, Validating, and Launching Cohort-Based Online Courses (Thiết kế, kiểm chứng và ra mắt khóa học trực tuyến theo mô hình Cohort)

> **Category / Danh mục:** Career, Productivity & Creator | **Repository:** `vbc-official/pro-online-course-cohort-launcher` | **License:** MIT

- **EN:** Guides creators and practitioners from course idea validation and pre-selling through backward-designed curriculum, live cohort delivery, and post-cohort testimonial flywheels.
- **VI:** **Thiết kế, kiểm chứng và ra mắt khóa học trực tuyến theo mô hình Cohort** - Hướng dẫn chuyên gia từ bước kiểm chứng ý tưởng và bán trước khóa học đến thiết kế giáo trình ngược, giảng dạy trực tiếp theo khóa và tạo vòng lặp đánh giá học viên.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Designing, Validating, and Launching Cohort-Based Online Courses** (**Thiết kế, kiểm chứng và ra mắt khóa học trực tuyến theo mô hình Cohort**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Launching a first cohort-based course (CBC) or workshop series without spending months building unseen videos.
- Validating market demand via a founding beta cohort before scaling.
- Designing interactive live sessions, accountability mechanics, and hands-on capstone projects.
- Structuring a 14-day ethical launch campaign.

**Sample Prompts (EN / VI):**
- *"Use `pro-online-course-cohort-launcher` to execute Designing, Validating, and Launching Cohort-Based Online Courses for my current project."*
- *"Áp dụng skill `pro-online-course-cohort-launcher` (Thiết kế, kiểm chứng và ra mắt khóa học trực tuyến theo mô hình Cohort) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Designing, Validating, and Launching Cohort-Based Online Courses."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Sell Before You Build: Validate willingness to pay with a pilot/beta cohort using an outline before recording full assets.
- Transformation Over Information: Students buy a specific before-to-after outcome, not 40 hours of passive lecture slides.
- Active Application Beats Passive Watching: Every module needs a concrete exercise, peer review, or live workshop.
- Small Founding Cohorts Win: 10-20 engaged beta students generate better feedback and case studies than 200 silent lurkers.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Target Student & Transformation** | Who the course is for, starting skill level, and measurable end-state after completion. |
| **Course Format & Duration** | Length (e.g., 2-week sprint, 4-week cohort), live call cadence, and target ticket price. |
| **Existing Audience & Channels** | Email list size, social following, or B2B/community distribution channels. |
| **Delivery Stack** | Tools available (Zoom, Circle/Discord/Slack, Notion, Maven/Teachable, Stripe/Gumroad). |

**Sample JSON Payload (`input.json`):**
```json
{
  "Target Student & Transformation": "<Who the course is for, starting skill level, and>",
  "Course Format & Duration": "<Length (e.g., 2-week sprint, 4-week cohort), liv>",
  "Existing Audience & Channels": "<Email list size, social following, or B2B/commun>",
  "Delivery Stack": "<Tools available (Zoom, Circle/Discord/Slack, Not>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Validate the Pain Point & Craft the Outcome Promise
  - Interview 5-10 target students to capture their exact language around frustrations and desired outcomes.
  - Write a clear positioning statement: 'In [X weeks], [Target Student] will build/achieve [Specific Outcome] without [Common Roadblock].'

### Step 2: Backward-Design the Lean Curriculum
  - Define the final capstone deliverable first, then map 3-5 weekly milestones required to complete it.
  - Split each week into short async pre-work (<30 min) + 60-90 min live interactive workshop/feedback.

### Step 3: Launch a Founding Beta Pre-Sale
  - Build a concise 1-page landing page with syllabus, dates, price (discounted beta tier), and a simple refund guarantee.
  - Run a 10-to-14-day launch sequence: Problem awareness -> Behind-the-scenes syllabus -> Student Q&A/Webinar -> Cart close.

### Step 4: Deliver High-Touch Cohort Experience
  - Run structured onboarding (welcome survey, kickoff call, accountability pods).
  - Collect mid-cohort pulse feedback in Week 2 to fix friction in real time.

### Step 5: Capture Proof and Systemize Cohort 2
  - Gather specific video/written testimonials and before/after student work immediately at graduation while excitement peaks.
  - Document curriculum friction points and FAQ answers within 72 hours to upgrade Cohort 2.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Pre-Sale Validation Gate: Set a minimum viable enrollment threshold (e.g., 8-10 paid seats); refund or pivot if unmet.
- 70/30 Live Session Split: Spend <=30% of live time lecturing and >=70% on live hot-seats, breakouts, Q&A, and exercises.
- 48-Hour Testimonial Capture: Request testimonials during the final live graduation session using 3 guided prompt questions.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Spending 4 months recording 50 studio videos in isolation only to sell 2 seats on launch day.
- [!] Cramming 5 years of knowledge into a 4-week course, overwhelming students into dropping out by Week 2.
- [!] Pricing too low ($29) for a live cohort, attracting low-commitment buyers and burning out the instructor.
- [!] Launching with zero warm-up emails and expecting a single tweet to fill the cohort.

### Verification Checklist
- [ ] Course positioning statement and backward-designed 4-week syllabus.
- [ ] High-converting landing page wireframe and beta pricing structure.
- [ ] 14-day launch email/content sequence outline.
- [ ] Cohort onboarding, live session run-of-show, and testimonial capture templates.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/pro-online-course-cohort-launcher.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\pro-online-course-cohort-launcher` (Windows) or `~/.gemini/config/plugins/pro-online-course-cohort-launcher` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/pro-online-course-cohort-launcher/` into `.agents/skills/pro-online-course-cohort-launcher` or `.claude/skills/pro-online-course-cohort-launcher`.

### Repository Layout / Cấu trúc tệp
```text
pro-online-course-cohort-launcher/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/pro-online-course-cohort-launcher/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).

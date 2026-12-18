#!/usr/bin/env python3
"""Python runner and input validator for pro-online-course-cohort-launcher."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "492",
  "slug": "pro-online-course-cohort-launcher",
  "title": "Designing, Validating, and Launching Cohort-Based Online Courses",
  "description": "Guides creators and practitioners from course idea validation and pre-selling through backward-designed curriculum, live cohort delivery, and post-cohort testimonial flywheels.",
  "category": "Career, Productivity & Creator",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Target Student & Transformation",
      "detail": "Who the course is for, starting skill level, and measurable end-state after completion."
    },
    {
      "field": "Course Format & Duration",
      "detail": "Length (e.g., 2-week sprint, 4-week cohort), live call cadence, and target ticket price."
    },
    {
      "field": "Existing Audience & Channels",
      "detail": "Email list size, social following, or B2B/community distribution channels."
    },
    {
      "field": "Delivery Stack",
      "detail": "Tools available (Zoom, Circle/Discord/Slack, Notion, Maven/Teachable, Stripe/Gumroad)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Validate the Pain Point & Craft the Outcome Promise",
      "actions": [
        "Interview 5-10 target students to capture their exact language around frustrations and desired outcomes.",
        "Write a clear positioning statement: 'In [X weeks], [Target Student] will build/achieve [Specific Outcome] without [Common Roadblock].'"
      ]
    },
    {
      "stepTitle": "Backward-Design the Lean Curriculum",
      "actions": [
        "Define the final capstone deliverable first, then map 3-5 weekly milestones required to complete it.",
        "Split each week into short async pre-work (<30 min) + 60-90 min live interactive workshop/feedback."
      ]
    },
    {
      "stepTitle": "Launch a Founding Beta Pre-Sale",
      "actions": [
        "Build a concise 1-page landing page with syllabus, dates, price (discounted beta tier), and a simple refund guarantee.",
        "Run a 10-to-14-day launch sequence: Problem awareness -> Behind-the-scenes syllabus -> Student Q&A/Webinar -> Cart close."
      ]
    },
    {
      "stepTitle": "Deliver High-Touch Cohort Experience",
      "actions": [
        "Run structured onboarding (welcome survey, kickoff call, accountability pods).",
        "Collect mid-cohort pulse feedback in Week 2 to fix friction in real time."
      ]
    },
    {
      "stepTitle": "Capture Proof and Systemize Cohort 2",
      "actions": [
        "Gather specific video/written testimonials and before/after student work immediately at graduation while excitement peaks.",
        "Document curriculum friction points and FAQ answers within 72 hours to upgrade Cohort 2."
      ]
    }
  ],
  "rules": [
    "Pre-Sale Validation Gate: Set a minimum viable enrollment threshold (e.g., 8-10 paid seats); refund or pivot if unmet.",
    "70/30 Live Session Split: Spend <=30% of live time lecturing and >=70% on live hot-seats, breakouts, Q&A, and exercises.",
    "48-Hour Testimonial Capture: Request testimonials during the final live graduation session using 3 guided prompt questions."
  ],
  "pitfalls": [
    "Spending 4 months recording 50 studio videos in isolation only to sell 2 seats on launch day.",
    "Cramming 5 years of knowledge into a 4-week course, overwhelming students into dropping out by Week 2.",
    "Pricing too low ($29) for a live cohort, attracting low-commitment buyers and burning out the instructor.",
    "Launching with zero warm-up emails and expecting a single tweet to fill the cohort."
  ],
  "checklist": [
    "Course positioning statement and backward-designed 4-week syllabus.",
    "High-converting landing page wireframe and beta pricing structure.",
    "14-day launch email/content sequence outline.",
    "Cohort onboarding, live session run-of-show, and testimonial capture templates."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())

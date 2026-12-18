#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };

#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="492"
SKILL_SLUG="pro-online-course-cohort-launcher"
REPO_URL="https://github.com/vbc-official/pro-online-course-cohort-launcher.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Target Student & Transformation" "Who the course is for, starting skill level, and measurable end-state after completion."
  printf '  - %s: %s\n' "Course Format & Duration" "Length (e.g., 2-week sprint, 4-week cohort), live call cadence, and target ticket price."
  printf '  - %s: %s\n' "Existing Audience & Channels" "Email list size, social following, or B2B/community distribution channels."
  printf '  - %s: %s\n' "Delivery Stack" "Tools available (Zoom, Circle/Discord/Slack, Notion, Maven/Teachable, Stripe/Gumroad)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Course positioning statement and backward-designed 4-week syllabus."
  printf '%s\n' "2. [ ] High-converting landing page wireframe and beta pricing structure."
  printf '%s\n' "3. [ ] 14-day launch email/content sequence outline."
  printf '%s\n' "4. [ ] Cohort onboarding, live session run-of-show, and testimonial capture templates."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac

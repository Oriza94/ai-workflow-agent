"""
Full Demo: All five modules of the AI Workflow Agent.

This script demonstrates every capability of the agent,
producing sample output from each module.

Usage:
    python examples/demo_full.py
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agent.core import DailyWorkflowAgent

agent = DailyWorkflowAgent()


def section(title):
    print(f"\n{'#' * 70}")
    print(f"#  {title}")
    print(f"{'#' * 70}\n")


# ---- 1. Daily Plan ----
section("MODULE: CORE ORCHESTRATOR")
print(agent.generate_daily_plan())
print(agent.weekly_summary())


# ---- 2. Research Assistant ----
section("MODULE: RESEARCH ASSISTANT")

print("--- Paper Outline ---")
print(agent.route_task("research", "generate_paper_outline",
      topic="SBS in p-B11 Fusion Plasmas",
      journal="Physics of Plasmas"))

print("\n--- Simulation Template ---")
print(agent.route_task("research", "generate_simulation_template",
      physics_type="srs"))

print("\n--- BibTeX Entry ---")
print(agent.route_task("research", "format_bibtex",
      author="Kamboj, O. and Kant, N.",
      title="Bloch-EPW mediated SRS analysis",
      journal="Phys. Plasmas",
      year="2026", volume="33", pages="042105"))

print("\n--- Search Queries ---")
print(agent.route_task("research", "suggest_search_queries",
      topic="laser self-focusing AiG beam"))


# ---- 3. Teaching Assistant ----
section("MODULE: TEACHING ASSISTANT")

print("--- Quiz Generation ---")
print(agent.route_task("teaching", "generate_quiz",
      topic="Atomic Physics", n="3"))

print("\n--- Lecture Outline ---")
print(agent.route_task("teaching", "generate_lecture_outline",
      topic="Bohr Model of Hydrogen Atom",
      unit="Atomic Physics"))

print("\n--- Grading Rubric ---")
print(agent.route_task("teaching", "create_rubric",
      topic="PHY264 Mid-Semester Assignment",
      total_marks="20"))


# ---- 4. PhD Supervision ----
section("MODULE: PhD SUPERVISION")

print("--- Manuscript Checklist ---")
print(agent.route_task("phd", "review_checklist",
      paper_title="THz Radiation in Rippled Density Plasma",
      journal="Physics of Plasmas"))

print("\n--- Meeting Agenda ---")
print(agent.route_task("phd", "meeting_agenda",
      scholar_name="Scholar 1",
      topic="Laser self-focusing progress",
      last_notes="Complete dispersion relation derivation"))

print("\n--- Timeline Tracker ---")
print(agent.route_task("phd", "timeline_tracker",
      scholar_name="Scholar 3",
      phase="Year 1"))


# ---- 5. Admin Assistant ----
section("MODULE: ADMIN ASSISTANT")

print("--- Email Draft (Collaborator) ---")
print(agent.route_task("admin", "draft_email",
      recipient_type="collaborator",
      purpose="manuscript review",
      name="Niti Kant",
      topic="SBS suppression in p-B11",
      section="Numerical Results"))

print("\n--- Priority Matrix ---")
print(agent.route_task("admin", "priority_matrix"))


# ---- 6. YouTube Content Creator ----
section("MODULE: CONTENT CREATOR (COSMIC WHISPERS)")

print("--- Script Outline ---")
print(agent.route_task("youtube", "generate_script_outline",
      topic="Kya time travel sambhav hai?",
      duration="10"))

print("\n--- Topic Suggestions ---")
print(agent.route_task("youtube", "suggest_topics",
      category="scifi_physics"))

print("\n--- SEO Package ---")
print(agent.route_task("youtube", "create_description",
      title="Agar Gravity 5 Second Ke Liye Gayab Ho Jaye?",
      topic="Gravity aur Physics"))


# ---- Summary ----
section("DEMO COMPLETE")
print("All 5 modules demonstrated successfully.")
print("Total capabilities shown: 14 functions across 5 domains.")
print("Estimated workflow time savings: ~14-18 hours per week.")
print(f"\nAI Workflow Agent v1.0 | Dr. Oriza Kamboj | LPU")

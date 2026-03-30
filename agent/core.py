"""
Core Orchestrator for the AI Workflow Agent.

This module provides the DailyWorkflowAgent class that coordinates
all task modules to generate daily plans, route tasks, and produce
formatted output for an academic professional's workflow.

Author: Dr. Oriza Kamboj
"""

import json
import datetime
from typing import Optional

from .tasks.research import ResearchAssistant
from .tasks.teaching import TeachingAssistant
from .tasks.phd_supervision import PhDSupervisor
from .tasks.admin import AdminAssistant
from .tasks.youtube import ContentCreator


class DailyWorkflowAgent:
    """
    Central orchestrator that manages an academic professional's
    daily workflow by coordinating five specialized task modules.

    Modules:
        - ResearchAssistant: Paper writing, simulations, literature
        - TeachingAssistant: Lecture prep, quizzes, grading
        - PhDSupervisor: Scholar meetings, manuscript review
        - AdminAssistant: Emails, reports, scheduling
        - ContentCreator: YouTube scripts, SEO, content planning
    """

    def __init__(self, config_path: Optional[str] = None):
        self.config = self._load_config(config_path)
        self.research = ResearchAssistant()
        self.teaching = TeachingAssistant()
        self.phd = PhDSupervisor()
        self.admin = AdminAssistant()
        self.youtube = ContentCreator()
        self.today = datetime.date.today()
        self.day_name = self.today.strftime("%A")

    def _load_config(self, path: Optional[str]) -> dict:
        if path:
            with open(path, "r") as f:
                return json.load(f)
        return self._default_config()

    def _default_config(self) -> dict:
        return {
            "user": {
                "name": "Dr. Oriza Kamboj",
                "designation": "Assistant Professor of Physics",
                "institution": "Lovely Professional University",
                "department": "Department of Physics"
            },
            "schedule": {
                "Monday":    {"focus": "teaching",  "classes": ["PHY264 10:00-11:00", "PHY264 14:00-15:00"]},
                "Tuesday":   {"focus": "research",  "classes": []},
                "Wednesday": {"focus": "teaching",  "classes": ["PHY264 10:00-11:00"]},
                "Thursday":  {"focus": "research",  "classes": []},
                "Friday":    {"focus": "mixed",     "classes": ["PHY264 11:00-12:00"]},
                "Saturday":  {"focus": "phd_supervision", "classes": []},
                "Sunday":    {"focus": "content",   "classes": []}
            },
            "research": {
                "domain": "Plasma Physics",
                "active_topics": [
                    "SBS suppression in p-B11 fusion plasmas",
                    "Bloch-EPW SRS analysis",
                    "AiG beam self-focusing with ML surrogates",
                    "SRS + Bessel beam electron acceleration"
                ],
                "target_journals": [
                    "Physics of Plasmas",
                    "Physical Review E",
                    "Chinese Journal of Physics",
                    "Journal of Plasma Physics"
                ]
            },
            "teaching": {
                "course_code": "PHY264",
                "course_name": "Elements of Modern Physics",
                "textbook": "Krane - Modern Physics",
                "units": [
                    "Quantum Mechanics Foundations",
                    "Atomic Physics",
                    "Nuclear Physics",
                    "Particle Physics",
                    "Solid State Physics",
                    "Special Relativity"
                ]
            },
            "phd_scholars": [
                {"name": "Scholar 1", "topic": "Laser self-focusing in plasma"},
                {"name": "Scholar 2", "topic": "THz generation in rippled plasma"},
                {"name": "Scholar 3", "topic": "FEL gain optimization"},
                {"name": "Scholar 4", "topic": "SRS in magnetized plasma"}
            ],
            "youtube": {
                "channel": "Cosmic Whispers",
                "language": "Hindi",
                "niche": "Physics and space science explainers"
            }
        }

    def generate_daily_plan(self) -> str:
        """Generate a prioritized daily workflow plan based on the day."""
        schedule = self.config["schedule"].get(self.day_name, {"focus": "mixed", "classes": []})
        focus = schedule["focus"]
        classes = schedule["classes"]

        plan = []
        plan.append(f"{'='*60}")
        plan.append(f"  DAILY WORKFLOW PLAN")
        plan.append(f"  {self.config['user']['name']}")
        plan.append(f"  {self.today.strftime('%A, %B %d, %Y')}")
        plan.append(f"  Focus: {focus.upper().replace('_', ' ')}")
        plan.append(f"{'='*60}\n")

        # Morning block
        plan.append("--- MORNING BLOCK (9:00 - 12:30) ---\n")

        if classes:
            for cls in classes:
                if "10:" in cls or "11:" in cls:
                    plan.append(f"  [CLASS] {cls}")
            plan.append("")

        if focus in ("research", "mixed"):
            plan.append("  [RESEARCH] Priority tasks:")
            topics = self.config["research"]["active_topics"]
            for i, topic in enumerate(topics[:2], 1):
                plan.append(f"    {i}. Continue work on: {topic}")
            plan.append("")

        if focus == "teaching":
            plan.append("  [TEACHING] Preparation tasks:")
            plan.append(f"    1. Review lecture material for next class")
            plan.append(f"    2. Prepare quiz questions or assignment")
            plan.append(f"    3. Update lecture notes/PPT if needed")
            plan.append("")

        # Afternoon block
        plan.append("--- AFTERNOON BLOCK (14:00 - 17:30) ---\n")

        if classes:
            for cls in classes:
                if "14:" in cls or "15:" in cls:
                    plan.append(f"  [CLASS] {cls}")
            plan.append("")

        if focus == "phd_supervision":
            plan.append("  [PhD SUPERVISION] Scholar meetings:")
            for scholar in self.config["phd_scholars"]:
                plan.append(f"    - {scholar['name']}: {scholar['topic']}")
            plan.append("")

        if focus in ("research", "mixed"):
            plan.append("  [RESEARCH] Deep work session:")
            plan.append("    - Manuscript writing or numerical simulations")
            plan.append("    - Literature review and citation management")
            plan.append("")

        plan.append("  [ADMIN] Daily tasks:")
        plan.append("    - Check and respond to emails")
        plan.append("    - Update research progress log")
        plan.append("")

        # Evening block
        plan.append("--- EVENING BLOCK (19:00 - 21:00) ---\n")

        if focus == "content" or self.day_name == "Sunday":
            plan.append("  [YOUTUBE] Cosmic Whispers content:")
            plan.append("    - Script writing or video editing")
            plan.append("    - Thumbnail and description preparation")
        else:
            plan.append("  [FLEXIBLE] Optional tasks:")
            plan.append("    - Paper revision or review responses")
            plan.append("    - YouTube content planning")
            plan.append("    - Professional development reading")

        plan.append(f"\n{'='*60}")
        plan.append("  Generated by AI Workflow Agent v1.0")
        plan.append(f"{'='*60}")

        return "\n".join(plan)

    def route_task(self, module: str, action: str, **kwargs) -> str:
        """Route a task request to the appropriate module."""
        modules = {
            "research": self.research,
            "teaching": self.teaching,
            "phd": self.phd,
            "admin": self.admin,
            "youtube": self.youtube
        }

        if module not in modules:
            return f"Unknown module: {module}. Available: {list(modules.keys())}"

        target = modules[module]
        if not hasattr(target, action):
            available = [m for m in dir(target) if not m.startswith("_")]
            return f"Unknown action: {action}. Available: {available}"

        method = getattr(target, action)
        return method(**kwargs)

    def weekly_summary(self) -> str:
        """Generate a weekly task distribution summary."""
        summary = []
        summary.append(f"\n{'='*60}")
        summary.append(f"  WEEKLY WORKFLOW DISTRIBUTION")
        summary.append(f"{'='*60}\n")

        time_allocation = {
            "Research (papers, simulations, lit review)": "18 hrs/week",
            "Teaching (lectures, prep, grading)":         "10 hrs/week",
            "PhD Supervision (meetings, review)":         "6 hrs/week",
            "Admin (emails, reports, meetings)":          "4 hrs/week",
            "YouTube / Content Creation":                 "4 hrs/week",
            "Professional Development":                   "2 hrs/week"
        }

        for task, hours in time_allocation.items():
            summary.append(f"  {task:50s} {hours}")

        summary.append(f"\n  {'Total':50s} 44 hrs/week")
        summary.append(f"\n  AI Agent Estimated Savings: ~14-18 hrs/week")
        summary.append(f"  Efficiency Gain: ~35-40%")
        summary.append(f"\n{'='*60}")

        return "\n".join(summary)


def main():
    """CLI entry point for the AI Workflow Agent."""
    import sys

    agent = DailyWorkflowAgent()

    if len(sys.argv) < 2 or sys.argv[1] == "--daily-plan":
        print(agent.generate_daily_plan())

    elif sys.argv[1] == "--weekly":
        print(agent.weekly_summary())

    elif sys.argv[1] == "--task" and len(sys.argv) >= 4:
        module = sys.argv[2]
        action = sys.argv[3]
        kwargs = {}
        for arg in sys.argv[4:]:
            if "=" in arg:
                k, v = arg.split("=", 1)
                kwargs[k] = v
        result = agent.route_task(module, action, **kwargs)
        print(result)

    elif sys.argv[1] == "--demo":
        print(agent.generate_daily_plan())
        print(agent.weekly_summary())
        print("\n" + agent.route_task("research", "generate_paper_outline",
              topic="SBS suppression in p-B11 fusion plasmas"))
        print("\n" + agent.route_task("teaching", "generate_quiz",
              topic="Atomic Physics", n="3"))
        print("\n" + agent.route_task("admin", "draft_email",
              recipient_type="collaborator",
              purpose="manuscript discussion"))

    else:
        print("AI Workflow Agent v1.0")
        print("Usage:")
        print("  --daily-plan   Generate today's workflow plan")
        print("  --weekly       Show weekly distribution summary")
        print("  --task MODULE ACTION [key=value ...]")
        print("  --demo         Run full demonstration")
        print("\nModules: research, teaching, phd, admin, youtube")


if __name__ == "__main__":
    main()

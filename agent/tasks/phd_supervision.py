"""
PhD Supervision Module.

Provides tools for managing PhD scholar meetings,
manuscript review checklists, timeline tracking,
and literature guidance.

Author: Dr. Oriza Kamboj
"""

from datetime import date, timedelta


class PhDSupervisor:
    """Automates PhD supervision workflow tasks."""

    JOURNAL_CHECKLISTS = {
        "Physics of Plasmas": [
            "Abstract within 250 words",
            "PACS/AIP subject classification codes included",
            "All figures in EPS or high-resolution PNG (300 dpi)",
            "References in AIP format (revtex4-2 bibliography)",
            "Supplementary material separated if any",
            "Cover letter addressing scope and novelty",
            "Suggested reviewers (3-5 names with emails)",
            "Conflict of interest statement",
            "Data availability statement"
        ],
        "Physical Review E": [
            "Abstract within 200 words",
            "PACS numbers included",
            "Figures: EPS format preferred",
            "revtex4-2 document class with aps,pre options",
            "References in APS format",
            "Supplementary material as separate file",
            "Cover letter with brief summary",
            "Suggested and opposed reviewers"
        ],
        "default": [
            "Abstract within journal word limit",
            "Figures in required format and resolution",
            "References in journal citation style",
            "Cover letter prepared",
            "All authors have reviewed and approved",
            "Plagiarism check completed (<15%)",
            "Language and grammar reviewed",
            "Equations numbered consistently",
            "All figures and tables referenced in text"
        ]
    }

    def review_checklist(self, paper_title: str = "Manuscript",
                         journal: str = "default") -> str:
        """Generate a pre-submission review checklist for a specific journal."""
        checks = self.JOURNAL_CHECKLISTS.get(journal, self.JOURNAL_CHECKLISTS["default"])

        output = []
        output.append(f"{'='*60}")
        output.append(f"  MANUSCRIPT REVIEW CHECKLIST")
        output.append(f"  Paper: {paper_title}")
        output.append(f"  Target: {journal}")
        output.append(f"  Date: {date.today().isoformat()}")
        output.append(f"{'='*60}\n")

        output.append("CONTENT QUALITY:")
        output.append("  [ ] Title is specific and informative")
        output.append("  [ ] Abstract states objective, method, key result")
        output.append("  [ ] Introduction establishes clear research gap")
        output.append("  [ ] Theoretical model is complete and self-consistent")
        output.append("  [ ] Numerical results match analytical predictions")
        output.append("  [ ] Discussion compares with existing literature")
        output.append("  [ ] Conclusion summarizes contributions clearly\n")

        output.append("TECHNICAL ACCURACY:")
        output.append("  [ ] All equations dimensionally consistent")
        output.append("  [ ] Parameter values physically reasonable")
        output.append("  [ ] Plots have proper labels, units, and legends")
        output.append("  [ ] No plots with grid lines or titles (publication style)")
        output.append("  [ ] Error analysis or convergence tests included\n")

        output.append(f"JOURNAL-SPECIFIC ({journal}):")
        for check in checks:
            output.append(f"  [ ] {check}")

        output.append(f"\n{'='*60}")
        return "\n".join(output)

    def meeting_agenda(self, scholar_name: str = "Scholar",
                       topic: str = "Research Progress",
                       last_notes: str = "") -> str:
        """Generate a structured weekly meeting agenda for a PhD scholar."""
        today = date.today()
        next_meeting = today + timedelta(days=7)

        agenda = []
        agenda.append(f"{'='*60}")
        agenda.append(f"  PhD SCHOLAR MEETING AGENDA")
        agenda.append(f"  Scholar: {scholar_name}")
        agenda.append(f"  Supervisor: Dr. Oriza Kamboj")
        agenda.append(f"  Date: {today.isoformat()}")
        agenda.append(f"  Topic: {topic}")
        agenda.append(f"{'='*60}\n")

        agenda.append("1. PROGRESS REVIEW (10 min)")
        agenda.append("   - What was accomplished since last meeting?")
        agenda.append("   - Any deviations from planned timeline?")
        if last_notes:
            agenda.append(f"   - Follow-up on: {last_notes}")
        agenda.append("")

        agenda.append("2. TECHNICAL DISCUSSION (20 min)")
        agenda.append("   - Review current results/derivations")
        agenda.append("   - Identify and resolve technical difficulties")
        agenda.append("   - Discuss physical interpretation of results")
        agenda.append("")

        agenda.append("3. LITERATURE AND CONTEXT (5 min)")
        agenda.append("   - New relevant papers found this week?")
        agenda.append("   - How does current work position against literature?")
        agenda.append("")

        agenda.append("4. NEXT STEPS AND TARGETS (10 min)")
        agenda.append(f"   - Tasks for the coming week (by {next_meeting.isoformat()}):")
        agenda.append("     a. ___________________________")
        agenda.append("     b. ___________________________")
        agenda.append("     c. ___________________________")
        agenda.append("")

        agenda.append("5. PUBLICATION PLANNING (5 min)")
        agenda.append("   - Manuscript status and target journal")
        agenda.append("   - Remaining sections/figures needed")
        agenda.append(f"\n{'='*60}")

        return "\n".join(agenda)

    def timeline_tracker(self, scholar_name: str = "Scholar",
                         phase: str = "Year 2") -> str:
        """Generate a PhD milestone timeline tracker."""
        milestones = {
            "Year 1": [
                ("Literature review completion", "Month 6"),
                ("Research gap identification", "Month 8"),
                ("Methodology finalization", "Month 10"),
                ("First simulation results", "Month 12")
            ],
            "Year 2": [
                ("Paper 1 submission", "Month 14"),
                ("Paper 2 draft completion", "Month 18"),
                ("Comprehensive exam preparation", "Month 20"),
                ("Paper 2 submission", "Month 22")
            ],
            "Year 3": [
                ("Paper 3 submission", "Month 26"),
                ("Thesis writing begins", "Month 30"),
                ("Pre-submission seminar", "Month 33"),
                ("Thesis submission", "Month 36")
            ]
        }

        output = []
        output.append(f"PhD TIMELINE: {scholar_name} ({phase})")
        output.append("=" * 50)

        for milestone, target in milestones.get(phase, []):
            output.append(f"  [ ] {milestone:.<40} {target}")

        return "\n".join(output)

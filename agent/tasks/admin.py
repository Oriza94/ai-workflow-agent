"""
Admin Assistant Module.

Provides tools for email drafting, report templates,
and daily task prioritization for academic administration.

Author: Dr. Oriza Kamboj
"""

from datetime import date


class AdminAssistant:
    """Automates administrative workflow tasks."""

    EMAIL_TEMPLATES = {
        "collaborator": {
            "subject": "Regarding our collaborative manuscript",
            "greeting": "Dear Prof. {name},",
            "body": [
                "I hope this email finds you well.",
                "",
                "I am writing to discuss the progress on our joint manuscript on {topic}.",
                "I have completed the {section} section and would appreciate your review",
                "at your earliest convenience.",
                "",
                "Please find the latest draft attached. I have highlighted the",
                "changes made since our last discussion.",
                "",
                "Looking forward to your valuable feedback."
            ],
            "closing": "With warm regards,\nDr. Oriza Kamboj\nAssistant Professor, Department of Physics\nLovely Professional University"
        },
        "journal_editor": {
            "subject": "Manuscript Submission: {topic}",
            "greeting": "Dear Editor,",
            "body": [
                "Please find enclosed our manuscript titled \"{topic}\"",
                "for consideration for publication in {journal}.",
                "",
                "This work presents {contribution}.",
                "The manuscript has not been published elsewhere and is not",
                "under consideration by any other journal.",
                "",
                "We suggest the following reviewers:",
                "1. ___________________________",
                "2. ___________________________",
                "3. ___________________________",
                "",
                "We look forward to your favorable response."
            ],
            "closing": "Sincerely,\nDr. Oriza Kamboj\n(Corresponding Author)\nDepartment of Physics, LPU"
        },
        "hod": {
            "subject": "Monthly Research Progress Report",
            "greeting": "Respected Sir/Madam,",
            "body": [
                "I am submitting my monthly research progress report for {month}.",
                "",
                "Research Activities:",
                "- Papers published/submitted: ___",
                "- Conferences attended: ___",
                "- PhD scholars progress: ___",
                "",
                "Teaching Activities:",
                "- Course: PHY264 Elements of Modern Physics",
                "- Syllabus completion: ___% ",
                "",
                "Request you to kindly acknowledge receipt."
            ],
            "closing": "Respectfully,\nDr. Oriza Kamboj\nAssistant Professor, Department of Physics"
        }
    }

    def draft_email(self, recipient_type: str = "collaborator",
                    purpose: str = "manuscript discussion",
                    **kwargs) -> str:
        """Generate a professional email draft."""
        template = self.EMAIL_TEMPLATES.get(recipient_type,
                                            self.EMAIL_TEMPLATES["collaborator"])

        output = []
        output.append(f"{'='*60}")
        output.append(f"  EMAIL DRAFT")
        output.append(f"  Type: {recipient_type}")
        output.append(f"  Purpose: {purpose}")
        output.append(f"{'='*60}\n")

        subject = template["subject"].format(
            topic=kwargs.get("topic", "[Topic]"),
            **{k: v for k, v in kwargs.items() if k != "topic"}
        )
        output.append(f"Subject: {subject}\n")
        output.append(template["greeting"].format(
            name=kwargs.get("name", "[Name]")
        ))
        output.append("")

        for line in template["body"]:
            formatted = line.format(
                topic=kwargs.get("topic", "[Topic]"),
                section=kwargs.get("section", "[section]"),
                journal=kwargs.get("journal", "[Journal]"),
                contribution=kwargs.get("contribution", "[key contribution]"),
                month=kwargs.get("month", date.today().strftime("%B %Y")),
                **{k: v for k, v in kwargs.items()
                   if k not in ("topic", "section", "journal", "contribution", "month")}
            )
            output.append(formatted)

        output.append("")
        output.append(template["closing"])
        output.append(f"\n{'='*60}")
        return "\n".join(output)

    def priority_matrix(self, tasks: str = "") -> str:
        """Generate an Eisenhower priority matrix for daily tasks."""
        output = []
        output.append(f"{'='*60}")
        output.append(f"  DAILY PRIORITY MATRIX")
        output.append(f"  Date: {date.today().isoformat()}")
        output.append(f"{'='*60}\n")

        output.append("  URGENT + IMPORTANT (Do First):")
        output.append("  +---------------------------------+")
        output.append("  | 1. ___________________________  |")
        output.append("  | 2. ___________________________  |")
        output.append("  +---------------------------------+\n")

        output.append("  NOT URGENT + IMPORTANT (Schedule):")
        output.append("  +---------------------------------+")
        output.append("  | 1. ___________________________  |")
        output.append("  | 2. ___________________________  |")
        output.append("  +---------------------------------+\n")

        output.append("  URGENT + NOT IMPORTANT (Delegate):")
        output.append("  +---------------------------------+")
        output.append("  | 1. ___________________________  |")
        output.append("  +---------------------------------+\n")

        output.append("  NOT URGENT + NOT IMPORTANT (Eliminate):")
        output.append("  +---------------------------------+")
        output.append("  | 1. ___________________________  |")
        output.append("  +---------------------------------+")
        output.append(f"\n{'='*60}")

        return "\n".join(output)

    def generate_annual_report(self, year: str = "2025-26") -> str:
        """Generate an annual academic performance report template."""
        output = []
        output.append(f"ANNUAL ACADEMIC PERFORMANCE REPORT: {year}")
        output.append("=" * 60)
        output.append(f"Name: Dr. Oriza Kamboj")
        output.append(f"Designation: Assistant Professor")
        output.append(f"Department: Physics, LPU\n")

        sections = [
            ("RESEARCH OUTPUT", [
                "Journal Papers Published (SCI/Scopus): ___",
                "Journal Papers Under Review: ___",
                "Conference Papers/Presentations: ___",
                "h-index: ___ | Citations: ___",
                "Research Projects (funded): ___"
            ]),
            ("TEACHING", [
                "Courses Taught: PHY264 Elements of Modern Physics",
                "Student Feedback Score: ___/5",
                "New Pedagogical Methods Adopted: ___",
                "Course Material Developed: ___"
            ]),
            ("PhD SUPERVISION", [
                "Scholars Enrolled: 4",
                "Scholars Completed: ___",
                "Papers Published with Scholars: ___"
            ]),
            ("PROFESSIONAL DEVELOPMENT", [
                "Workshops/FDPs Attended: ___",
                "Certifications Earned: ___",
                "Journal Reviewer Service: ___"
            ])
        ]

        for title, items in sections:
            output.append(f"\n{title}")
            output.append("-" * 40)
            for item in items:
                output.append(f"  {item}")

        return "\n".join(output)

"""
Generate HRDC Assignment Submission PDF.

Creates a professionally formatted PDF summarizing
the AI Workflow Agent design and capabilities.

Usage:
    python generate_submission_pdf.py
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.lib.units import inch, cm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, HRFlowable
)
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
import os

# --- Color Scheme (matching previous HRDC submissions) ---
NAVY = HexColor("#1B2A4A")
ORANGE = HexColor("#F37021")
CREAM = HexColor("#FFF8F0")
DARK = HexColor("#2C2C2C")
GREY = HexColor("#666666")
LIGHT_GREY = HexColor("#E8E8E8")
WHITE = HexColor("#FFFFFF")
BLUE_ACCENT = HexColor("#2E86AB")

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "HRDC_Assignment_AI_Agent.pdf")


def create_styles():
    styles = getSampleStyleSheet()

    styles.add(ParagraphStyle(
        name="CoverTitle",
        fontName="Helvetica-Bold",
        fontSize=22,
        textColor=NAVY,
        alignment=TA_CENTER,
        spaceAfter=10
    ))
    styles.add(ParagraphStyle(
        name="CoverSubtitle",
        fontName="Helvetica",
        fontSize=13,
        textColor=ORANGE,
        alignment=TA_CENTER,
        spaceAfter=6
    ))
    styles.add(ParagraphStyle(
        name="AuthorInfo",
        fontName="Helvetica",
        fontSize=11,
        textColor=DARK,
        alignment=TA_CENTER,
        spaceAfter=4
    ))
    styles.add(ParagraphStyle(
        name="SectionHead",
        fontName="Helvetica-Bold",
        fontSize=14,
        textColor=NAVY,
        spaceBefore=16,
        spaceAfter=8
    ))
    styles.add(ParagraphStyle(
        name="SubHead",
        fontName="Helvetica-Bold",
        fontSize=11,
        textColor=BLUE_ACCENT,
        spaceBefore=10,
        spaceAfter=4
    ))
    styles.add(ParagraphStyle(
        name="BodyText2",
        fontName="Helvetica",
        fontSize=10,
        textColor=DARK,
        alignment=TA_JUSTIFY,
        spaceAfter=6,
        leading=14
    ))
    styles.add(ParagraphStyle(
        name="BulletItem",
        fontName="Helvetica",
        fontSize=10,
        textColor=DARK,
        leftIndent=20,
        spaceAfter=3,
        leading=13
    ))
    styles.add(ParagraphStyle(
        name="CodeBlock",
        fontName="Courier",
        fontSize=8.5,
        textColor=DARK,
        backColor=LIGHT_GREY,
        leftIndent=15,
        rightIndent=15,
        spaceAfter=6,
        leading=11
    ))
    return styles


def build_table(data, col_widths=None):
    """Build a styled table."""
    t = Table(data, colWidths=col_widths)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 9),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 1), (-1, -1), 9),
        ("BACKGROUND", (0, 1), (-1, -1), CREAM),
        ("GRID", (0, 0), (-1, -1), 0.5, GREY),
        ("ALIGN", (0, 0), (-1, -1), "LEFT"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
    ]))
    return t


def generate_pdf():
    doc = SimpleDocTemplate(
        OUTPUT_FILE,
        pagesize=A4,
        topMargin=1.5*cm,
        bottomMargin=1.5*cm,
        leftMargin=2*cm,
        rightMargin=2*cm
    )

    styles = create_styles()
    story = []

    # ---- COVER SECTION ----
    story.append(Spacer(1, 1.5*inch))
    story.append(Paragraph("AI Workflow Agent", styles["CoverTitle"]))
    story.append(Paragraph("for Academic Professionals", styles["CoverTitle"]))
    story.append(Spacer(1, 0.3*inch))
    story.append(Paragraph(
        "Designing a Personal AI Agent to Optimize Daily Faculty Workflow",
        styles["CoverSubtitle"]
    ))
    story.append(Spacer(1, 0.5*inch))
    story.append(HRFlowable(width="60%", color=ORANGE, thickness=2))
    story.append(Spacer(1, 0.3*inch))
    story.append(Paragraph("Dr. Oriza Kamboj", styles["AuthorInfo"]))
    story.append(Paragraph("Assistant Professor, Department of Physics", styles["AuthorInfo"]))
    story.append(Paragraph("Lovely Professional University, Punjab, India", styles["AuthorInfo"]))
    story.append(Spacer(1, 0.3*inch))
    story.append(Paragraph("HRDC Faculty Development Programme", styles["AuthorInfo"]))
    story.append(Paragraph("Assignment: AI Agent Design for Workflow Efficiency", styles["AuthorInfo"]))
    story.append(Paragraph("March 2026", styles["AuthorInfo"]))
    story.append(Spacer(1, 0.5*inch))
    story.append(Paragraph(
        "GitHub Repository: github.com/[username]/ai-workflow-agent",
        styles["AuthorInfo"]
    ))

    story.append(PageBreak())

    # ---- 1. PROBLEM STATEMENT ----
    story.append(Paragraph("1. Problem Statement", styles["SectionHead"]))
    story.append(Paragraph(
        "Academic professionals manage multiple parallel responsibilities: research, teaching, "
        "PhD supervision, administrative duties, and increasingly, digital content creation. "
        "A significant portion of the time spent on these activities involves repetitive, "
        "template-driven tasks such as formatting papers, generating quizzes, drafting emails, "
        "and structuring meeting agendas. These tasks, while necessary, consume cognitive bandwidth "
        "that could be directed toward higher-order creative and analytical work.",
        styles["BodyText2"]
    ))
    story.append(Paragraph(
        "This project presents an AI-powered workflow agent specifically designed for my daily "
        "activities as an Assistant Professor of Physics at LPU. The agent automates repetitive "
        "tasks across five domains, with an estimated time savings of 14 to 18 hours per week.",
        styles["BodyText2"]
    ))

    # Time distribution table
    story.append(Paragraph("Weekly Time Distribution (Before Agent)", styles["SubHead"]))
    time_data = [
        ["Activity", "Hours/Week", "Automatable Tasks"],
        ["Research (papers, simulations, literature)", "18", "Paper scaffolding, BibTeX, search queries"],
        ["Teaching (lectures, prep, grading)", "10", "Quiz generation, rubrics, lecture outlines"],
        ["PhD Supervision (meetings, reviews)", "6", "Meeting agendas, checklists, timelines"],
        ["Administration (emails, reports)", "4", "Email drafts, report templates"],
        ["YouTube / Content Creation", "4", "Script outlines, SEO, topic planning"],
        ["Professional Development", "2", "--"],
        ["Total", "44", "~14-18 hrs saveable"],
    ]
    story.append(build_table(time_data, col_widths=[2.5*inch, 1*inch, 3*inch]))
    story.append(Spacer(1, 0.2*inch))

    # ---- 2. AGENT ARCHITECTURE ----
    story.append(Paragraph("2. Agent Architecture", styles["SectionHead"]))
    story.append(Paragraph(
        "The agent follows a modular hub-and-spoke architecture. A central orchestrator "
        "(DailyWorkflowAgent) receives user requests and routes them to five specialized task "
        "modules. Each module operates independently and produces formatted, ready-to-use output.",
        styles["BodyText2"]
    ))

    arch_data = [
        ["Component", "File", "Responsibility"],
        ["Core Orchestrator", "agent/core.py", "Daily plan, task routing, weekly summaries"],
        ["Research Assistant", "agent/tasks/research.py", "LaTeX outlines, simulations, BibTeX, lit search"],
        ["Teaching Assistant", "agent/tasks/teaching.py", "Quizzes (MCQ bank), lecture outlines, rubrics"],
        ["PhD Supervisor", "agent/tasks/phd_supervision.py", "Meeting agendas, review checklists, timelines"],
        ["Admin Assistant", "agent/tasks/admin.py", "Email drafts, priority matrix, annual reports"],
        ["Content Creator", "agent/tasks/youtube.py", "Script outlines, topic suggestions, YouTube SEO"],
    ]
    story.append(build_table(arch_data, col_widths=[1.5*inch, 2*inch, 3*inch]))
    story.append(Spacer(1, 0.15*inch))

    story.append(Paragraph("Design Principles", styles["SubHead"]))
    principles = [
        "<b>Modular:</b> Each domain is an independent module. Add or remove without affecting others.",
        "<b>Offline-First:</b> Works entirely without API keys using template-based generation.",
        "<b>Personalized:</b> Configured for PHY264, plasma physics research, Cosmic Whispers channel.",
        "<b>Practical Output:</b> Every function produces real, usable output (LaTeX, emails, quizzes).",
    ]
    for p in principles:
        story.append(Paragraph(f"  {p}", styles["BulletItem"]))

    story.append(PageBreak())

    # ---- 3. MODULE DETAILS ----
    story.append(Paragraph("3. Module Capabilities", styles["SectionHead"]))

    modules = [
        ("3.1 Research Assistant", [
            ("generate_paper_outline()", "Topic, journal", "Complete LaTeX skeleton", "~30 min"),
            ("generate_simulation_template()", "Physics type", "Python simulation starter", "~20 min"),
            ("format_bibtex()", "Citation details", "Formatted BibTeX entry", "~2 min"),
            ("suggest_search_queries()", "Topic", "Scholar/arXiv/WoS queries", "~10 min"),
        ]),
        ("3.2 Teaching Assistant", [
            ("generate_quiz()", "Topic, count", "MCQ quiz + answer key", "~45 min"),
            ("generate_lecture_outline()", "Topic, unit", "50-min structured outline", "~30 min"),
            ("create_rubric()", "Topic, marks", "Weighted grading rubric", "~15 min"),
        ]),
        ("3.3 PhD Supervisor", [
            ("review_checklist()", "Title, journal", "Pre-submission checklist", "~20 min"),
            ("meeting_agenda()", "Scholar, topic", "Structured meeting agenda", "~15 min"),
            ("timeline_tracker()", "Scholar, phase", "PhD milestone tracker", "~10 min"),
        ]),
        ("3.4 Admin Assistant", [
            ("draft_email()", "Type, purpose", "Professional email draft", "~10 min"),
            ("priority_matrix()", "--", "Eisenhower priority matrix", "~5 min"),
            ("generate_annual_report()", "Year", "Annual report template", "~60 min"),
        ]),
        ("3.5 Content Creator (Cosmic Whispers)", [
            ("generate_script_outline()", "Topic, duration", "Timestamped script", "~30 min"),
            ("suggest_topics()", "Category", "Curated topic lists", "~15 min"),
            ("create_description()", "Title, topic", "YouTube SEO package", "~15 min"),
        ]),
    ]

    for mod_title, functions in modules:
        story.append(Paragraph(mod_title, styles["SubHead"]))
        func_data = [["Function", "Input", "Output", "Time Saved"]]
        for f in functions:
            func_data.append(list(f))
        story.append(build_table(func_data, col_widths=[1.8*inch, 1.2*inch, 2*inch, 0.8*inch]))
        story.append(Spacer(1, 0.1*inch))

    story.append(PageBreak())

    # ---- 4. EFFICIENCY ANALYSIS ----
    story.append(Paragraph("4. Efficiency Impact Analysis", styles["SectionHead"]))

    eff_data = [
        ["Module", "Before", "After", "Savings/Week"],
        ["Research", "5 hrs", "3 hrs", "2 hrs"],
        ["Teaching", "6 hrs", "2.5 hrs", "3.5 hrs"],
        ["PhD Supervision", "4 hrs", "2 hrs", "2 hrs"],
        ["Administration", "3 hrs", "1 hr", "2 hrs"],
        ["YouTube", "3 hrs", "1 hr", "2 hrs"],
        ["Total", "21 hrs", "9.5 hrs", "~11.5 hrs"],
    ]
    story.append(build_table(eff_data, col_widths=[1.5*inch, 1.2*inch, 1.2*inch, 1.2*inch]))
    story.append(Spacer(1, 0.15*inch))

    story.append(Paragraph("Qualitative Benefits", styles["SubHead"]))
    benefits = [
        "<b>Consistency:</b> Standardized templates ensure best practices across all outputs.",
        "<b>Reduced cognitive load:</b> Repetitive formatting decisions are pre-made.",
        "<b>Faster onboarding:</b> New PhD scholars receive structured agendas from day one.",
        "<b>Quality control:</b> Journal-specific checklists prevent desk rejections.",
        "<b>Content pipeline:</b> Systematic topic planning for regular YouTube uploads.",
    ]
    for b in benefits:
        story.append(Paragraph(f"  {b}", styles["BulletItem"]))

    # ---- 5. TECHNOLOGY STACK ----
    story.append(Paragraph("5. Technology Stack", styles["SectionHead"]))
    tech_data = [
        ["Component", "Technology", "Purpose"],
        ["Language", "Python 3.10 (Anaconda)", "Core development"],
        ["AI Coding", "Claude Code (Anthropic)", "Agent development"],
        ["AI Writing", "Claude (Anthropic)", "Research writing assistance"],
        ["AI Images", "gpt-image-1.5 (OpenAI)", "Teaching illustrations"],
        ["AI Video", "Kling AI", "YouTube content creation"],
        ["IDE", "Spyder (Anaconda)", "Python development"],
        ["LaTeX", "Overleaf + revtex4-2", "Paper writing"],
        ["Version Control", "Git + GitHub", "Code management"],
    ]
    story.append(build_table(tech_data, col_widths=[1.3*inch, 2*inch, 2.5*inch]))

    # ---- 6. FUTURE ROADMAP ----
    story.append(Paragraph("6. Future Roadmap", styles["SectionHead"]))
    road_data = [
        ["Phase", "Enhancement", "Status"],
        ["v1.0", "Template-based agent, 5 modules, CLI", "Complete"],
        ["v1.5", "Claude API integration for intelligent suggestions", "Planned"],
        ["v2.0", "Overleaf API for direct LaTeX collaboration", "Planned"],
        ["v2.5", "arXiv API for automated literature monitoring", "Planned"],
        ["v3.0", "LMS integration for automated grade upload", "Planned"],
    ]
    story.append(build_table(road_data, col_widths=[0.8*inch, 3.5*inch, 1.2*inch]))

    # ---- 7. HOW TO USE ----
    story.append(Paragraph("7. Usage Instructions", styles["SectionHead"]))
    story.append(Paragraph(
        "The agent is available as a public GitHub repository. Clone and run:",
        styles["BodyText2"]
    ))
    commands = [
        "git clone https://github.com/[username]/ai-workflow-agent.git",
        "cd ai-workflow-agent",
        "python -m agent --daily-plan    # Generate today's plan",
        "python -m agent --demo          # Full demonstration",
        "python examples/demo_full.py    # All modules demo",
    ]
    for cmd in commands:
        story.append(Paragraph(cmd, styles["CodeBlock"]))

    story.append(Spacer(1, 0.3*inch))
    story.append(HRFlowable(width="100%", color=NAVY, thickness=1))
    story.append(Spacer(1, 0.15*inch))
    story.append(Paragraph(
        "Submitted as part of HRDC Faculty Development Programme on AI Integration, LPU, March 2026.",
        styles["AuthorInfo"]
    ))
    story.append(Paragraph(
        "Built with Claude Code (Anthropic) by Dr. Oriza Kamboj",
        styles["AuthorInfo"]
    ))

    doc.build(story)
    print(f"PDF generated: {OUTPUT_FILE}")


if __name__ == "__main__":
    generate_pdf()

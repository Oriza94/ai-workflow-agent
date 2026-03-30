# AI Workflow Agent for Academic Professionals

> A modular, Python-based AI agent designed to streamline the daily workflow of a physics faculty member, covering research, teaching, PhD supervision, administration, and content creation.

**Author:** Dr. Oriza Kamboj
**Designation:** Assistant Professor, Department of Physics
**Institution:** Lovely Professional University, Punjab, India
**Programme:** HRDC Faculty Development Programme on AI Integration
**Date:** March 2026

---

## Problem Statement

Academic professionals juggle multiple responsibilities daily: research, teaching, supervision, administration, and increasingly, digital content creation. Many tasks within these domains are repetitive and template-driven, making them ideal candidates for AI-assisted automation.

### My Weekly Time Distribution (Before Agent)

| Activity | Hours/Week | Automatable Tasks |
|----------|-----------|-------------------|
| Research (papers, simulations, literature) | 18 | Paper scaffolding, BibTeX, search queries |
| Teaching (lectures, prep, grading) | 10 | Quiz generation, rubrics, lecture outlines |
| PhD Supervision (meetings, reviews) | 6 | Meeting agendas, checklists, timelines |
| Administration (emails, reports) | 4 | Email drafts, report templates, scheduling |
| YouTube / Content Creation | 4 | Script outlines, SEO, topic planning |
| Professional Development | 2 | -- |
| **Total** | **44** | **~14-18 hrs saveable** |

**Goal:** Reduce repetitive task time by **35-40%** through intelligent automation.

---

## Agent Architecture

```mermaid
graph TB
    User["User (CLI / Script)"] --> Core["DailyWorkflowAgent<br/>(core.py)"]
    Config["config.json<br/>Schedule, Preferences"] --> Core

    Core --> R["ResearchAssistant<br/>research.py"]
    Core --> T["TeachingAssistant<br/>teaching.py"]
    Core --> P["PhDSupervisor<br/>phd_supervision.py"]
    Core --> A["AdminAssistant<br/>admin.py"]
    Core --> Y["ContentCreator<br/>youtube.py"]

    R --> R1["Paper Outline Generator"]
    R --> R2["Simulation Scaffolder"]
    R --> R3["BibTeX Formatter"]
    R --> R4["Literature Search Queries"]

    T --> T1["Quiz Generator (MCQ Bank)"]
    T --> T2["Lecture Outline Builder"]
    T --> T3["Grading Rubric Creator"]

    P --> P1["Manuscript Review Checklist"]
    P --> P2["Meeting Agenda Generator"]
    P --> P3["PhD Timeline Tracker"]

    A --> A1["Email Draft Templates"]
    A --> A2["Priority Matrix"]
    A --> A3["Annual Report Template"]

    Y --> Y1["Script Outline Generator"]
    Y --> Y2["Topic Suggester"]
    Y --> Y3["YouTube SEO Package"]

    Core --> Out["Output<br/>Terminal / File / Markdown"]

    style Core fill:#1B2A4A,stroke:#F37021,color:#fff
    style R fill:#2E86AB,stroke:#fff,color:#fff
    style T fill:#A23B72,stroke:#fff,color:#fff
    style P fill:#F18F01,stroke:#fff,color:#fff
    style A fill:#C73E1D,stroke:#fff,color:#fff
    style Y fill:#3B1F2B,stroke:#fff,color:#fff
```

### Design Principles

1. **Modular:** Each domain (research, teaching, etc.) is an independent module. Add or remove modules without affecting others.
2. **No API Keys Required:** The prototype works entirely offline using template-based generation. API hooks are designed for future LLM integration.
3. **Personalized:** Configured for my actual workflow: PHY264 course, plasma physics research, Cosmic Whispers YouTube channel.
4. **Practical Output:** Every function produces real, usable output (LaTeX files, email drafts, quiz papers) rather than placeholder text.

---

## Modules in Detail

### 1. Research Assistant (`agent/tasks/research.py`)

Automates the repetitive setup work in research paper writing and numerical simulations.

| Function | Input | Output | Time Saved |
|----------|-------|--------|------------|
| `generate_paper_outline()` | Topic, journal name | Complete LaTeX skeleton with revtex4-2 setup, author blocks, section hints | ~30 min/paper |
| `generate_simulation_template()` | Physics type (srs/sbs/epw/thz) | Starter Python script with constants, plasma parameters, plotting boilerplate | ~20 min/script |
| `format_bibtex()` | Author, title, journal, etc. | Properly formatted BibTeX entry | ~2 min/entry |
| `suggest_search_queries()` | Research topic | Formatted queries for Google Scholar, arXiv, Web of Science | ~10 min/review |

**Example Output: Paper Outline**
```
\documentclass[aip, pop, reprint]{revtex4-2}
\usepackage{graphicx, amsmath, amssymb}
\begin{document}
\title{SBS Suppression in p-B11 Fusion Plasmas}
\author{Dr. Oriza Kamboj}
\affiliation{Department of Physics, LPU, Punjab, India}
\author{Niti Kant}
\affiliation{Department of Physics, University of Allahabad, India}
...
```

### 2. Teaching Assistant (`agent/tasks/teaching.py`)

Streamlines lecture preparation, assessment creation, and grading for PHY264 Elements of Modern Physics.

| Function | Input | Output | Time Saved |
|----------|-------|--------|------------|
| `generate_quiz()` | Topic, number of questions | MCQ quiz with Bloom's taxonomy levels + answer key | ~45 min/quiz |
| `generate_lecture_outline()` | Topic, unit | 50-min structured outline with learning objectives | ~30 min/lecture |
| `create_rubric()` | Topic, total marks | Weighted grading rubric with criteria breakdown | ~15 min/rubric |

**Built-in Question Bank:** Covers Atomic Physics, Nuclear Physics, and Quantum Mechanics with questions tagged by Bloom's taxonomy level (Remember, Understand, Apply, Analyze).

### 3. PhD Supervisor (`agent/tasks/phd_supervision.py`)

Manages the supervision workflow for 4 PhD scholars in plasma physics.

| Function | Input | Output | Time Saved |
|----------|-------|--------|------------|
| `review_checklist()` | Paper title, journal | Journal-specific pre-submission checklist | ~20 min/paper |
| `meeting_agenda()` | Scholar name, topic, last notes | Structured 50-min meeting agenda with follow-ups | ~15 min/meeting |
| `timeline_tracker()` | Scholar name, phase (Year 1/2/3) | PhD milestone tracker with standard deadlines | ~10 min/tracker |

**Journal-Specific Checklists:** Pre-built for Physics of Plasmas, Physical Review E, with a generic template for other journals.

### 4. Admin Assistant (`agent/tasks/admin.py`)

Handles routine administrative communication and reporting.

| Function | Input | Output | Time Saved |
|----------|-------|--------|------------|
| `draft_email()` | Recipient type, purpose, details | Professional email draft (collaborator/editor/HoD) | ~10 min/email |
| `priority_matrix()` | Task list | Eisenhower matrix (urgent/important quadrants) | ~5 min/day |
| `generate_annual_report()` | Academic year | Complete annual performance report template | ~60 min/year |

**Email Templates:** Pre-configured for three common academic scenarios: collaborator correspondence, journal editor communication, and HoD reporting.

### 5. Content Creator (`agent/tasks/youtube.py`)

Supports the Cosmic Whispers Hindi science YouTube channel with content planning and SEO.

| Function | Input | Output | Time Saved |
|----------|-------|--------|------------|
| `generate_script_outline()` | Topic, duration | Timestamped script structure with section guidance | ~30 min/video |
| `suggest_topics()` | Category (optional) | Curated topic lists across 4 categories (20+ topics) | ~15 min/session |
| `create_description()` | Title, topic | YouTube description, chapters, tags, and hashtags | ~15 min/video |

**Topic Categories:** Quantum Mysteries, Space and Cosmos, Sci-Fi Physics Explainers, Everyday Physics.

---

## Installation and Usage

### Prerequisites
- Python 3.8+ (Anaconda recommended)
- No external API keys required

### Setup
```bash
git clone https://github.com/YOUR_USERNAME/ai-workflow-agent.git
cd ai-workflow-agent
pip install -r requirements.txt
```

### Quick Start

**Generate today's workflow plan:**
```bash
python -m agent --daily-plan
```

**Run full demonstration of all modules:**
```bash
python -m agent --demo
```

**Use specific module functions:**
```bash
python -m agent --task research generate_paper_outline topic="SRS in Plasma"
python -m agent --task teaching generate_quiz topic="Nuclear Physics" n=5
python -m agent --task admin draft_email recipient_type=collaborator
python -m agent --task youtube generate_script_outline topic="Black Holes"
```

**Run example scripts:**
```bash
python examples/demo_full.py        # All modules demo
python examples/demo_research.py    # Research module only
python examples/demo_daily_plan.py  # Daily plan + weekly summary
```

---

## Sample Output: Daily Plan

```
============================================================
  DAILY WORKFLOW PLAN
  Dr. Oriza Kamboj
  Monday, March 30, 2026
  Focus: TEACHING
============================================================

--- MORNING BLOCK (9:00 - 12:30) ---

  [CLASS] PHY264 10:00-11:00

  [TEACHING] Preparation tasks:
    1. Review lecture material for next class
    2. Prepare quiz questions or assignment
    3. Update lecture notes/PPT if needed

--- AFTERNOON BLOCK (14:00 - 17:30) ---

  [CLASS] PHY264 14:00-15:00

  [ADMIN] Daily tasks:
    - Check and respond to emails
    - Update research progress log

--- EVENING BLOCK (19:00 - 21:00) ---

  [FLEXIBLE] Optional tasks:
    - Paper revision or review responses
    - YouTube content planning
    - Professional development reading

============================================================
  Generated by AI Workflow Agent v1.0
============================================================
```

---

## Efficiency Impact Analysis

### Quantified Time Savings

| Module | Tasks Automated | Time Before | Time After | Savings |
|--------|----------------|------------|------------|---------|
| Research | Paper setup, BibTeX, lit search | 5 hrs/week | 3 hrs/week | **2 hrs** |
| Teaching | Quiz, rubric, lecture outline | 6 hrs/week | 2.5 hrs/week | **3.5 hrs** |
| PhD Supervision | Agendas, checklists, timelines | 4 hrs/week | 2 hrs/week | **2 hrs** |
| Admin | Emails, reports, scheduling | 3 hrs/week | 1 hr/week | **2 hrs** |
| YouTube | Scripts, SEO, planning | 3 hrs/week | 1 hr/week | **2 hrs** |
| **Total** | | **21 hrs** | **9.5 hrs** | **~11.5 hrs/week** |

### Qualitative Benefits

- **Consistency:** Standardized templates ensure every paper, quiz, and email follows best practices
- **Reduced cognitive load:** Repetitive decisions (formatting, structure, wording) are pre-made
- **Faster onboarding:** New PhD scholars receive structured meeting agendas from day one
- **Quality control:** Journal-specific checklists catch submission errors before they cause desk rejections

---

## Future Roadmap

| Phase | Enhancement | Status |
|-------|-------------|--------|
| **v1.0** (Current) | Template-based agent with 5 modules, CLI interface | Done |
| **v1.5** | Integration with Claude API for intelligent suggestions | Planned |
| **v2.0** | Overleaf API for direct LaTeX collaboration | Planned |
| **v2.5** | arXiv API for automated literature monitoring | Planned |
| **v3.0** | LMS integration for automated grade upload | Planned |
| **v3.5** | Voice-controlled daily briefing (Hindi/English) | Exploration |

---

## Technology Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| Language | Python 3.10 (Anaconda) | Core development |
| AI Coding | Claude Code (Anthropic) | Agent development and code generation |
| AI Writing | Claude (Anthropic) | Research writing assistance |
| AI Images | gpt-image-1.5 (OpenAI) | Teaching material illustrations |
| AI Video | Kling AI | YouTube content (Cosmic Whispers) |
| IDE | Spyder (Anaconda) | Python development |
| LaTeX | Overleaf + revtex4-2 | Paper writing |
| Version Control | Git + GitHub | Code management |

---

## Project Structure

```
ai-workflow-agent/
    README.md                          # This document
    requirements.txt                   # Python dependencies
    config/
        config.json                    # User preferences and schedule
    agent/
        __init__.py                    # Package initialization
        __main__.py                    # CLI entry point
        core.py                        # DailyWorkflowAgent orchestrator
        tasks/
            __init__.py
            research.py                # Research workflow automation
            teaching.py                # Teaching workflow automation
            phd_supervision.py         # PhD supervision tools
            admin.py                   # Administrative task automation
            youtube.py                 # Content creation tools
        utils/
            __init__.py
            output_formatter.py        # Output formatting utilities
    examples/
        demo_full.py                   # Complete demonstration
        demo_daily_plan.py             # Daily plan demo
        demo_research.py               # Research module demo
    output/                            # Generated files directory
```

---

## License

This project is developed as part of the HRDC Faculty Development Programme at Lovely Professional University. It is available for academic and educational use.

---

## Acknowledgments

- **HRDC, LPU** for the faculty development programme on AI integration
- **Anthropic (Claude Code)** for AI-assisted development
- **Prof. Niti Kant** for collaborative research that inspired the research module design

---

*Built with Claude Code by Dr. Oriza Kamboj, LPU*

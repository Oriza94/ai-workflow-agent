"""
Teaching Assistant Module.

Provides tools for lecture preparation, quiz generation,
assignment rubrics, and student feedback templates
for PHY264 Elements of Modern Physics.

Author: Dr. Oriza Kamboj
"""

import random
from datetime import date


class TeachingAssistant:
    """Automates repetitive teaching workflow tasks."""

    QUESTION_BANK = {
        "Atomic Physics": [
            {
                "q": "In Bohr's model of hydrogen atom, the radius of the nth orbit is proportional to:",
                "options": ["n", "n^2", "1/n", "1/n^2"],
                "answer": "n^2",
                "level": "Remember"
            },
            {
                "q": "The fine structure of spectral lines is explained by which quantum number?",
                "options": ["Principal (n)", "Orbital (l)", "Spin (s)", "Magnetic (m_l)"],
                "answer": "Spin (s)",
                "level": "Understand"
            },
            {
                "q": "The energy of an electron in the nth orbit of hydrogen atom is E_n = -13.6/n^2 eV. Calculate the energy required to excite an electron from n=2 to n=4.",
                "options": ["2.55 eV", "3.40 eV", "10.2 eV", "1.51 eV"],
                "answer": "2.55 eV",
                "level": "Apply"
            },
            {
                "q": "In Rutherford scattering, if the kinetic energy of alpha particles is doubled, the distance of closest approach will:",
                "options": ["Double", "Halve", "Remain same", "Quadruple"],
                "answer": "Halve",
                "level": "Analyze"
            },
            {
                "q": "The Lyman series of hydrogen spectrum lies in which region?",
                "options": ["Visible", "Ultraviolet", "Infrared", "X-ray"],
                "answer": "Ultraviolet",
                "level": "Remember"
            }
        ],
        "Nuclear Physics": [
            {
                "q": "The binding energy per nucleon is maximum for which element?",
                "options": ["Hydrogen", "Iron (Fe-56)", "Uranium", "Helium"],
                "answer": "Iron (Fe-56)",
                "level": "Remember"
            },
            {
                "q": "In beta-minus decay, a neutron is converted into:",
                "options": ["Proton + electron + neutrino",
                             "Proton + electron + antineutrino",
                             "Proton + positron + neutrino",
                             "Proton only"],
                "answer": "Proton + electron + antineutrino",
                "level": "Understand"
            },
            {
                "q": "The half-life of a radioactive substance is 20 minutes. What fraction remains after 1 hour?",
                "options": ["1/2", "1/4", "1/8", "1/16"],
                "answer": "1/8",
                "level": "Apply"
            }
        ],
        "Quantum Mechanics": [
            {
                "q": "The de Broglie wavelength of a particle with momentum p is:",
                "options": ["h/p", "p/h", "hp", "h^2/p"],
                "answer": "h/p",
                "level": "Remember"
            },
            {
                "q": "According to the Heisenberg uncertainty principle, if the uncertainty in position decreases, the uncertainty in momentum will:",
                "options": ["Decrease", "Increase", "Remain same", "Become zero"],
                "answer": "Increase",
                "level": "Understand"
            }
        ]
    }

    def generate_quiz(self, topic: str = "Atomic Physics", n: str = "5") -> str:
        """Generate a quiz with n MCQ questions on the given topic."""
        n = int(n)
        questions = self.QUESTION_BANK.get(topic, [])
        if not questions:
            available = list(self.QUESTION_BANK.keys())
            return f"Topic '{topic}' not found. Available: {available}"

        selected = questions[:min(n, len(questions))]

        quiz = []
        quiz.append(f"{'='*60}")
        quiz.append(f"  QUIZ: {topic}")
        quiz.append(f"  Course: PHY264 Elements of Modern Physics")
        quiz.append(f"  Date: {date.today().isoformat()}")
        quiz.append(f"  Total Questions: {len(selected)}")
        quiz.append(f"{'='*60}\n")

        for i, q in enumerate(selected, 1):
            quiz.append(f"Q{i}. [{q['level']}] {q['q']}")
            for j, opt in enumerate(q["options"]):
                quiz.append(f"    ({chr(65+j)}) {opt}")
            quiz.append("")

        quiz.append(f"{'='*60}")
        quiz.append("ANSWER KEY:")
        for i, q in enumerate(selected, 1):
            idx = q["options"].index(q["answer"])
            quiz.append(f"  Q{i}: ({chr(65+idx)}) {q['answer']}")
        quiz.append(f"{'='*60}")

        return "\n".join(quiz)

    def generate_lecture_outline(self, topic: str = "Bohr Model",
                                 unit: str = "Atomic Physics") -> str:
        """Generate a structured lecture outline with Bloom's taxonomy alignment."""
        outline = []
        outline.append(f"{'='*60}")
        outline.append(f"  LECTURE OUTLINE")
        outline.append(f"  Topic: {topic}")
        outline.append(f"  Unit: {unit} | Course: PHY264")
        outline.append(f"  Duration: 50 minutes")
        outline.append(f"{'='*60}\n")

        outline.append("1. INTRODUCTION (5 min)")
        outline.append(f"   - Recap of previous lecture")
        outline.append(f"   - Motivation: Why study {topic}?")
        outline.append(f"   - Learning Objectives (Bloom: Remember, Understand, Apply)\n")

        outline.append("2. THEORETICAL FRAMEWORK (15 min)")
        outline.append(f"   - Key assumptions and postulates")
        outline.append(f"   - Mathematical derivation (step by step)")
        outline.append(f"   - Physical interpretation of each step\n")

        outline.append("3. WORKED EXAMPLES (10 min)")
        outline.append(f"   - Numerical problem 1 (Apply level)")
        outline.append(f"   - Numerical problem 2 (Analyze level)\n")

        outline.append("4. VISUALIZATION AND DISCUSSION (10 min)")
        outline.append(f"   - Diagrams and energy level illustrations")
        outline.append(f"   - Real-world applications and experiments")
        outline.append(f"   - Common misconceptions to address\n")

        outline.append("5. ASSESSMENT AND WRAP-UP (10 min)")
        outline.append(f"   - Quick conceptual poll (2-3 questions)")
        outline.append(f"   - Summary of key takeaways")
        outline.append(f"   - Preview of next lecture topic")
        outline.append(f"   - Homework assignment\n")

        outline.append("RESOURCES:")
        outline.append(f"   - Krane, Modern Physics, Chapter relevant to {unit}")
        outline.append(f"   - PPT slides and lecture notes")
        outline.append(f"{'='*60}")

        return "\n".join(outline)

    def create_rubric(self, topic: str = "Assignment",
                      total_marks: str = "20") -> str:
        """Generate a grading rubric for assignments."""
        total = int(total_marks)
        rubric = []
        rubric.append(f"GRADING RUBRIC: {topic}")
        rubric.append(f"Total Marks: {total}\n")
        rubric.append(f"{'Criterion':<30} {'Excellent':>10} {'Good':>10} {'Fair':>10} {'Poor':>10}")
        rubric.append("-" * 70)

        criteria = [
            ("Conceptual Understanding", 0.30),
            ("Mathematical Accuracy", 0.25),
            ("Problem Solving Approach", 0.20),
            ("Presentation & Clarity", 0.15),
            ("Units & Dimensional Check", 0.10)
        ]

        for criterion, weight in criteria:
            full = round(total * weight)
            rubric.append(f"{criterion:<30} {full:>10} {round(full*0.75):>10} {round(full*0.5):>10} {round(full*0.25):>10}")

        rubric.append("-" * 70)
        rubric.append(f"{'TOTAL':<30} {total:>10}")
        return "\n".join(rubric)

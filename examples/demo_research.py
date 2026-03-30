"""
Demo: Research Assistant capabilities.

Usage:
    python examples/demo_research.py
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agent.tasks.research import ResearchAssistant

research = ResearchAssistant()

# 1. Generate a paper outline
print("=" * 60)
print("  DEMO: Paper Outline Generation")
print("=" * 60)
outline = research.generate_paper_outline(
    topic="Stimulated Brillouin Scattering Suppression in p-B11 Fusion Plasmas",
    journal="Physics of Plasmas"
)
print(outline)

# 2. Generate a simulation template
print("\n" + "=" * 60)
print("  DEMO: Simulation Template")
print("=" * 60)
sim = research.generate_simulation_template(physics_type="sbs")
print(sim)

# 3. Format a BibTeX entry
print("\n" + "=" * 60)
print("  DEMO: BibTeX Formatting")
print("=" * 60)
bib = research.format_bibtex(
    author="Kamboj, Oriza and Kant, Niti",
    title="Self-focusing of Airy-Gaussian beams in plasma",
    journal="Physics of Plasmas",
    year="2025",
    volume="32",
    pages="012301"
)
print(bib)

# 4. Literature search queries
print("\n" + "=" * 60)
print("  DEMO: Literature Search Queries")
print("=" * 60)
queries = research.suggest_search_queries(topic="SBS in proton-boron plasma")
print(queries)

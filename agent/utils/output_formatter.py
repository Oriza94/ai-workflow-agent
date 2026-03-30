"""
Output Formatter Utility.

Formats agent output into various formats: plain text,
markdown, and saves to files.

Author: Dr. Oriza Kamboj
"""

import os
from datetime import date


def save_to_file(content: str, filename: str, output_dir: str = "output") -> str:
    """Save formatted content to a file."""
    os.makedirs(output_dir, exist_ok=True)
    filepath = os.path.join(output_dir, filename)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
    return f"Saved to: {filepath}"


def to_markdown(title: str, content: str) -> str:
    """Wrap content in a markdown document structure."""
    md = []
    md.append(f"# {title}")
    md.append(f"*Generated: {date.today().isoformat()}*")
    md.append(f"*AI Workflow Agent v1.0*\n")
    md.append("---\n")
    md.append(content)
    return "\n".join(md)


def print_banner(text: str, width: int = 60) -> str:
    """Create a formatted banner for terminal output."""
    border = "=" * width
    padding = (width - len(text) - 2) // 2
    return f"{border}\n{' ' * padding} {text}\n{border}"

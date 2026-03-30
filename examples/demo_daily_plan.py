"""
Demo: Generate a daily workflow plan.

Usage:
    python examples/demo_daily_plan.py
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agent.core import DailyWorkflowAgent

agent = DailyWorkflowAgent()

# Generate and display daily plan
print(agent.generate_daily_plan())

# Also show weekly summary
print(agent.weekly_summary())

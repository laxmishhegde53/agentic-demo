"""Structured prompt template for the demo.

This is not meant to be a full LLM integration.
It's a demo scaffold showing how you'd structure agent instructions.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class PromptFrame:
    role: str
    mission: str
    context: str
    skills: str
    output: str

    def render(self) -> str:
        return (
            f"ROLE\n{self.role}\n\n"
            f"MISSION\n{self.mission}\n\n"
            f"CONTEXT\n{self.context}\n\n"
            f"SKILLS\n{self.skills}\n\n"
            f"OUTPUT\n{self.output}\n"
        )

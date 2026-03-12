"""Planning phase for the agentic demo.

Generates:
- TODO checklist
- PRD-like goal spec
- Tool contracts (input/output schemas)
"""

from __future__ import annotations

from pydantic import BaseModel, Field


class PRD(BaseModel):
    goal: str
    audience: str
    tone: str
    constraints: list[str]
    success_criteria: list[str]


class ToolContract(BaseModel):
    input_schema: dict
    output_schema: dict


class Plan(BaseModel):
    todos: list[str]
    prd: PRD
    contracts: dict[str, ToolContract]


def make_plan(user_prompt: str) -> Plan:
    # For a live demo, keep this deterministic and easy to explain.
    todos = [
        "Clarify the report framing (goal, audience, timeframe)",
        "Retrieve relevant EV market facts from local memory store",
        "Compute growth metrics from retrieved figures",
        "Draft a structured market report (exec summary, drivers, risks, outlook)",
        "Write the report to out/report.md",
    ]

    prd = PRD(
        goal="Produce a concise EV market report grounded in provided facts",
        audience="Business stakeholder (non-technical)",
        tone="Clear, structured, decision-oriented",
        constraints=[
            "Use only information found in the demo memory store",
            "Show calculations for any derived metrics",
            "Avoid invented statistics or citations",
        ],
        success_criteria=[
            "Report has clear sections and a short executive summary",
            "Includes at least one computed metric (e.g., growth rate)",
            "Outputs a Markdown file to out/report.md",
        ],
    )

    contracts = {
        "retrieve": ToolContract(
            input_schema={"query": "string"},
            output_schema={"snippets": "list[string]"},
        ),
        "calculator": ToolContract(
            input_schema={"expression": "string"},
            output_schema={"value": "number"},
        ),
        "write_file": ToolContract(
            input_schema={"path": "string", "content": "string"},
            output_schema={"ok": "boolean"},
        ),
    }

    return Plan(todos=todos, prd=prd, contracts=contracts)

"""Agentic demo runner.

This does NOT call an LLM. Instead, it simulates the *workflow*:
- naive: writes immediately
- planned: produces planning artifacts then executes TODOs with tools

The goal is to demo *structure* and *reliability*, not model quality.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from src.planner import make_plan
from src.prompts import PromptFrame
from src.skills.vector_db import retrieve
from src.skills.calculator import calculate
from src.skills.file_writer import write_file


def run_naive(prompt: str) -> str:
    # Intentionally generic and under-specified.
    return (
        "# EV Market Report (Naive)\n\n"
        "This report provides a high-level overview of the electric vehicle (EV) market.\n\n"
        "## Executive Summary\n\n"
        "EVs are growing rapidly due to technology improvements and policy support.\n\n"
        "## Drivers\n- Policy incentives\n- Battery cost declines\n- Consumer preference shifts\n\n"
        "## Risks\n- Supply chain issues\n- Charging infrastructure\n- Macro uncertainty\n\n"
        "## Outlook\nThe market is expected to continue growing.\n"
    )


def run_planned(prompt: str) -> str:
    plan = make_plan(prompt)

    print("\n=== PLANNING ARTIFACTS ===")
    print("\nTODOs:")
    for i, t in enumerate(plan.todos, 1):
        print(f"  {i}. {t}")

    print("\nPRD:")
    print(plan.prd.model_dump_json(indent=2))

    print("\nTool contracts:")
    contracts = {k: v.model_dump() for k, v in plan.contracts.items()}
    for k, v in contracts.items():
        print(f"- {k}: {v}")

    # Step 1: retrieve facts
    todo = plan.todos[1]
    context = {
        "current_todo": todo,
        "prd": plan.prd.model_dump(),
        "last_result": None,
    }
    print("\n=== STEP 1 CONTEXT WINDOW ===")
    print(context)

    snippets = retrieve("EV market sales 2022 2023 drivers risks")

    # Step 2: compute growth
    todo = plan.todos[2]
    context["current_todo"] = todo
    context["last_result"] = {"snippets": snippets[:2]}
    print("\n=== STEP 2 CONTEXT WINDOW ===")
    print(context)

    # Demo calc: growth rate from 10.5M to 14.0M
    growth = calculate("(14.0 - 10.5) / 10.5 * 100")

    # Step 3: draft report (structured prompt frame shown)
    todo = plan.todos[3]
    context["current_todo"] = todo
    context["last_result"] = {"growth_pct": growth}
    print("\n=== STEP 3 CONTEXT WINDOW ===")
    print(context)

    frame = PromptFrame(
        role="You are a market research analyst.",
        mission="Draft a concise EV market report using only provided snippets and computed metrics.",
        context="\n\n".join(snippets) + f"\n\nComputed YoY growth (2022→2023): {growth:.1f}%",
        skills="retrieve(query) -> snippets; calculator(expression) -> value; write_file(path, content) -> ok",
        output="Markdown report with Executive Summary, Market Snapshot, Drivers, Risks, Outlook.",
    )
    print("\n=== STRUCTURED PROMPT TEMPLATE ===")
    print(frame.render())

    report = (
        "# EV Market Report (Planned)\n\n"
        "## Executive Summary\n"
        "EV sales increased in the latest demo snapshot, supported by policy, improving costs, and charging build-out. "
        "This report is grounded only in the repo's demo data.\n\n"
        "## Market Snapshot\n"
        "- Demo global EV sales: 2022 = 10.5M, 2023 = 14.0M\n"
        f"- Computed YoY growth (2022→2023): **{growth:.1f}%**\n\n"
        "## Key Drivers\n"
        "- Policy support and incentives\n"
        "- Battery cost declines\n"
        "- Expanding charging networks\n\n"
        "## Key Risks\n"
        "- Supply chain volatility\n"
        "- Grid and infrastructure constraints\n"
        "- Affordability and macro uncertainty\n\n"
        "## Outlook\n"
        "Competition is intensifying, with differentiation increasingly driven by software, charging ecosystem, and scale.\n\n"
        "---\n"
        "### Sources (demo)\n"
        "All facts come from `data/memory.json` in this repo.\n"
    )

    # Step 4: write file
    todo = plan.todos[4]
    context["current_todo"] = todo
    context["last_result"] = {"report_preview": report[:120] + "..."}
    print("\n=== STEP 4 CONTEXT WINDOW ===")
    print(context)

    write_file("out/report.md", report)
    return report


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["naive", "planned"], default="planned")
    parser.add_argument("--prompt", required=True)
    args = parser.parse_args()

    if args.mode == "naive":
        report = run_naive(args.prompt)
        Path("out").mkdir(exist_ok=True)
        Path("out/report.md").write_text(report, encoding="utf-8")
        print("\nWrote out/report.md")
    else:
        report = run_planned(args.prompt)
        print("\nWrote out/report.md")


if __name__ == "__main__":
    main()

# Agentic Demo Repo (Naive vs Planned Agent)

This repo is a **demo** for showing why *"raw prompt → raw output"* fails and how an **agentic** workflow fixes it with:

- **Planning artifacts**: TODOs, PRD, tool contracts
- **Skills/tools**: retrieval, calculator, file writer
- **Minimal context window** per step
- **Structured prompting template**: ROLE / MISSION / CONTEXT / SKILLS / OUTPUT

## Quickstart

### 1) Setup

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2) Run the demo

**Naive mode (shows failure):**
```bash
python -m src.agent --mode naive --prompt "Create a market report on EVs"
```

**Planned mode (shows fix):**
```bash
python -m src.agent --mode planned --prompt "Create a market report on EVs"
```

Outputs:
- Console: planning artifacts + step-by-step execution
- `out/report.md`: the final generated report

## What to demo (talk track)

1. Run `--mode naive` → generic output, unclear goal/audience, weak structure.
2. Run `--mode planned`:
   - Prints **TODOs**, **PRD**, **Contracts**
   - Executes TODOs using **skills**
   - Prints a **minimal context window** each step
   - Produces `out/report.md`

## Repo layout

- `src/planner.py` — generates TODOs/PRD/contracts
- `src/agent.py` — naive vs planned flows
- `src/prompts.py` — structured prompt template
- `src/skills/` — simple “tools” (retrieval, calculator, file writer)
- `data/memory.json` — tiny local knowledge base


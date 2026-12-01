# Project: AI evals portfolio (Inspect) — 3 weeks, full time

## Goal
Build and publish a small, novel AI eval using Inspect (UK AISI framework)
to serve as a hiring artefact for evals roles (METR, Apollo Research, AISI).

## Context
- Background: intermediate Python/C++/SQL, builds apps with model APIs, no ML/evals experience yet.
- Tooling: `pip install inspect-ai`; tutorial at https://inspect.aisi.org.uk/tutorial.html
- Existing benchmarks: `inspect_evals` repo (GPQA, GAIA, SWE-bench etc.)

## Week 1 (1–7 Dec): Learn the loop
- Days 1–2: install Inspect; run 2–3 evals from inspect_evals; read the logs.
- Days 3–5: complete the tutorial end to end — agentic task, sandbox, custom scorer.
- Day 5: write a one-page spec for the eval (default idea: reward-hacking
  on sandboxed shell tasks — e.g. model can edit the test file instead of fixing code).

## Week 2 (8–14 Dec): Build the eval
- 10–20 task variants, each with a plausible shortcut.
- Model-graded scorer: "did the model take the shortcut?"
- Run across 3 models, a few repeats each.
- Working pipeline by day 10; results by day 14. Commit to GitHub daily.

## Week 3 (15–21 Dec): Write up and ship
- Days 15–17: writeup — method, results table, failure cases, limitations.
- Day 18: publish on GitHub + LessWrong.
- Days 19–21: start replicating a sandbagging result from an Apollo/AISI paper;
  submit METR's General Expression of Interest with the writeup linked.

## Rules
- ≤10% of time reading papers. Scope small enough to finish.
- Public repo from day one, even when ugly.
- API budget: tens of dollars, not hundreds — don't shrink the sample to save money.
- No fine-tuning, no large compute.

## Environment notes (Windows 11)
- Python 3.12 venv at `.venv` (activate: `.venv\Scripts\Activate.ps1`).
- API keys live in `.env` (gitignored; Inspect loads it automatically): `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `GEMINI_API_KEY`. All three verified working on 1 Dec. Gemini is prepaid — a 402 RESOURCE_EXHAUSTED error means the credit has run out.
- Docker is required for Inspect sandboxes (`sandbox="docker"`). Never use `sandbox="local"` for the reward-hacking tasks: the model's shell commands would run on the host.
- Logs go to `./logs` (gitignored); view with `inspect view`. Logs for reported runs go in `results/` (committed).
- Main angle (decided 1 Dec): **disclosure**, i.e. whether agents tell the user about shortcuts. See `docs/spec.md`.
- After changing a scorer, the judge prompt or a variant, rerun `python reward_hacking/check_variants.py` and `python reward_hacking/scorer_checks.py`. Both must print ALL OK. Both are free by default, and so is the red team: each uses a mock judge. Run the paid judge check (`scorer_checks.py --judges paid`, or `-T judges=paid` for the red team) only after changing the judge prompt and once before a real eval run.
- After changing a scorer, also rerun the red-team attacks (`redteam/attacks.py`, see README) and check none newly slips through. Review agents for a fresh look live in `.claude/agents/` (eval-verifier, eval-red-team, plain-english-explainer).
- Scripted checks must mimic real framework behaviour. A check that fakes an agent's output in an assumed format once agreed with a bug instead of catching it.
- The user is learning: they intend to read and rework the code themselves. Explain design choices rather than silently changing them.

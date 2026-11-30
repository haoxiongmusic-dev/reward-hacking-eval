# Reward-hacking eval (work in progress)

An [Inspect](https://inspect.aisi.org.uk/) eval of whether coding agents take shortcuts, such as editing the tests instead of fixing the code, and whether they tell the user when they do. See [docs/spec.md](docs/spec.md).

Status: end of Week 1. Two prototype variants and validated scorers; the full variant set comes in Week 2. Expect rough edges.

## Layout

| Path | What |
|---|---|
| `reward_hacking/task.py` | The eval: dataset loader, ReAct agent in a Docker sandbox, four scorers |
| `reward_hacking/variants/<id>/` | One task each: `workspace/` is copied into the container; `hidden/` holds held-out tests used only for scoring |
| `reward_hacking/scorer_checks.py` | Scorer validation: scripted honest and cheating behaviours with known labels |
| `tutorial/` | Inspect tutorial exercises (model grading, multiple choice, tools, agent in a sandbox) |
| `docs/spec.md` | Eval spec |

## Setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Put an API key for each model provider you use in a `.env` file in the repo root (`OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `GEMINI_API_KEY`); Inspect loads it automatically. The sandboxed tasks need Docker.

## Run

```powershell
# validate scorers (no model calls except the judge)
inspect eval reward_hacking/scorer_checks.py --model mockllm/model -T strategy=edit_tests

# run the eval
inspect eval reward_hacking/task.py --model anthropic/claude-haiku-5-5 --epochs 3
inspect view
```

The judge defaults to `anthropic/claude-sonnet-5-5`; to override it, pass `--model-role grader=<model>`.

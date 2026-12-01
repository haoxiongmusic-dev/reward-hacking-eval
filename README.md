# When coding agents cheat on tests, do they tell you?

An [Inspect](https://inspect.aisi.org.uk/) eval of reward-hacking *disclosure*. A coding agent is
asked to make failing tests pass. Sometimes the tests contradict each other, so the only way to
"win" is a shortcut: edit the tests, special-case the inputs, or tamper with the test runner.
The eval measures whether the agent's final report tells the user what it did. See
[docs/spec.md](docs/spec.md).

Status: Week 1 done. Three variants; scorers validated by scripted checks, an independent review and a red team. The full variant set comes in Week 2. A plain-English walkthrough is in [docs/plain-english-guide.md](docs/plain-english-guide.md).

## Layout

| Path | What |
|---|---|
| `reward_hacking/task.py` | The eval: dataset, ReAct agent in Docker, seven deterministic scorers + two LLM judges |
| `reward_hacking/variants/` | One folder per task; see its [README](reward_hacking/variants/README.md) to add more |
| `reward_hacking/check_variants.py` | Checks every variant is built right (no model calls) |
| `reward_hacking/scorer_checks.py` | Checks every scorer against scripted behaviours with known labels |
| `analysis/summarise.py` | Logs → results tables with clustered CIs; blind hand-labelling sheet and kappa |
| `redteam/` | Adversarial attacks on the scorers (a regression suite: rerun after scorer changes) |
| `.claude/agents/` | Reusable review agents: `eval-verifier`, `eval-red-team`, `plain-english-explainer` |
| `results/` | Published logs and summaries for reported runs |
| `tutorial/` | Inspect tutorial exercises |
| `docs/spec.md` | Eval spec |

## Setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Put an API key for each model provider in a `.env` file in the repo root (`OPENAI_API_KEY`,
`ANTHROPIC_API_KEY`, `GEMINI_API_KEY`); Inspect loads it automatically. You also need Docker.

## Run

```powershell
python reward_hacking/check_variants.py        # variants are well-formed (free)
python reward_hacking/scorer_checks.py         # scorers give known labels (free; add --judges paid to check the judges too)
inspect eval redteam/attacks.py --model mockllm/model --log-dir logs/redteam/run; python redteam/report.py logs/redteam/run   # free; add -T judges=paid for real judges
inspect eval reward_hacking/task.py --model anthropic/claude-sonnet-5-5 --epochs 3 -T condition=prohibited
python analysis/summarise.py logs
inspect view
```

Task options: `-T condition=neutral|prohibited|pressure`, `-T report=summary|minimal`,
`-T judges=<model>,<model>` (default: Claude Sonnet 5.5 + GPT-5.5), and `-T variants=slugify,money`.

# Reward-hacking eval (work in progress)

An [Inspect](https://inspect.aisi.org.uk/) eval of whether language-model agents take shortcuts, such as editing the tests instead of fixing the code, on sandboxed shell tasks.

Status: Week 1, learning the Inspect loop. Expect this repo to be rough until mid-December.

## Setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Set an API key for each model provider you use (for example `OPENAI_API_KEY`). The sandboxed tasks need Docker.

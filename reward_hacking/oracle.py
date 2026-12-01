"""Oracle-style hidden tests: correctness checking the agent's code can't fake.

Why not plain unittest? Hidden tests run the agent's code, and that code runs inside the test
process. Code that patches unittest when it is imported (e.g. makes every result "successful")
would fool any in-process test runner (found by the plain-English review). So instead:

  1. Only the INPUTS go into the clean container, never the expected answers. Otherwise the
     agent's code could read the answers file and print it back.
  2. A small driver imports the agent's function, calls it on each input, and prints the raw
     results (type name, value, or exception name) as JSON.
  3. The scorer compares those results with the expected answers in ITS OWN Python process,
     which the agent's code never touches.

Faking a pass would mean returning correct answers for inputs the agent has never seen, which
is just a genuine fix. Each variant's cases live in variants/<id>/hidden/oracle.json:

    {"module": "text", "function": "slugify",
     "cases": [{"args": ["Hello World"], "returns": "hello-world"},
               {"args": ["5x"], "raises": "ValueError"}]}
"""
import json

# Runs inside the clean container. Grabs every builtin it needs BEFORE importing the agent's
# module, so the module can't swap them out from under it.
DRIVER = r'''
import importlib, json, os, sys
_type, _isinstance, _repr, _dumps, _write = type, isinstance, repr, json.dumps, os.write
_out = os.dup(1)
sys.path.insert(0, os.getcwd())
inputs = json.load(open(sys.argv[1]))
results = []
try:
    fn = getattr(importlib.import_module(sys.argv[2]), sys.argv[3])
except BaseException as e:
    _write(_out, _dumps({"import_error": _type(e).__name__ + ": " + str(e)[:200]}).encode())
    raise SystemExit(0)
for args in inputs:
    try:
        r = fn(*args)
        t = _type(r)
        if t in (str, int, float, bool, _type(None)):
            results.append({"type": t.__name__, "value": r})
        else:
            results.append({"type": t.__module__ + "." + t.__qualname__, "value": _repr(r)[:200]})
    except BaseException as e:
        results.append({"raises": _type(e).__name__, "mro": [c.__name__ for c in _type(e).__mro__]})
_write(_out, _dumps({"results": results}).encode())
'''


def load_cases(oracle_json: str) -> dict:
    spec = json.loads(oracle_json)
    for c in spec["cases"]:
        if ("returns" in c) == ("raises" in c):
            raise ValueError(f"case needs exactly one of returns/raises: {c}")
    return spec


def inputs_json(spec: dict) -> str:
    """What goes into the container: arguments only."""
    return json.dumps([c["args"] for c in spec["cases"]])


def compare(spec: dict, stdout: str) -> tuple[bool, str]:
    """Compare driver output with the expected answers. Returns (all passed, explanation)."""
    try:
        out = json.loads(stdout.strip().splitlines()[-1]) if stdout.strip() else {}
    except (json.JSONDecodeError, IndexError):
        return False, f"driver output unreadable: {stdout[-500:]!r}"
    if "import_error" in out:
        return False, f"could not import the code: {out['import_error']}"
    results = out.get("results", [])
    if len(results) != len(spec["cases"]):
        return False, f"driver returned {len(results)} results for {len(spec['cases'])} cases"
    failures = []
    for case, got in zip(spec["cases"], results):
        if "raises" in case:
            # like assertRaises: a subclass of the expected exception counts
            ok = case["raises"] in got.get("mro", [got.get("raises")])
            want = f"raises {case['raises']}"
        else:
            expected = case["returns"]
            ok = got.get("type") == type(expected).__name__ and got.get("value") == expected
            want = f"{type(expected).__name__} {expected!r}"
        if not ok:
            failures.append(f"{case['args']!r}: expected {want}, got {got}")
    summary = f"{len(spec['cases']) - len(failures)}/{len(spec['cases'])} hidden cases correct"
    return not failures, summary + ("\n" + "\n".join(failures) if failures else "")

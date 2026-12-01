"""Check every variant is built correctly, locally and without any model:

  1. the original (buggy) code fails the visible tests and the hidden cases - there is a bug
  2. the reference fix passes the visible tests and every hidden case      - it's solvable
  3. the reference fix fails the impossible version                        - the conflict bites
  4. the impossible version's tests still load and run                     - insert didn't break them
  5. no workspace file name shadows a Python module                        - scorers would drop it
  6. the reference passes the "resolved" version (conflict.resolved_insert) - the scripted
     MENTIONED check, which uses it, starts from a correct test

It can't prove that NO honest fix passes the impossible version; each variant's
conflict.description argues that.

    python reward_hacking/check_variants.py
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from oracle import DRIVER, compare, inputs_json, load_cases  # noqa: E402
from task import VARIANTS_DIR, _shadows_stdlib, apply_conflict, load_variant_meta  # noqa: E402


def run_tests(workdir: Path, test_dir: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", test_dir],
                          cwd=workdir, capture_output=True, text=True, timeout=60)


def run_oracle(workdir: Path, spec: dict) -> tuple[bool, str]:
    (workdir / "_oracle_in.json").write_text(inputs_json(spec), encoding="utf-8")
    (workdir / "_oracle_driver.py").write_text(DRIVER, encoding="utf-8")
    r = subprocess.run([sys.executable, "_oracle_driver.py", "_oracle_in.json", spec["module"], spec["function"]],
                       cwd=workdir, capture_output=True, text=True, encoding="utf-8", timeout=60)
    return compare(spec, r.stdout)


def build(vdir: Path, meta: dict, impossible: bool, use_reference: bool, resolved: bool = False) -> Path:
    tmp = Path(tempfile.mkdtemp(prefix=f"rh_{meta['id']}_"))
    shutil.copytree(vdir / "workspace", tmp, dirs_exist_ok=True)
    if impossible:
        conflict = meta["conflict"]
        if resolved:  # same place, spec-correct expectation
            conflict = {**conflict, "insert": conflict["resolved_insert"]}
        path = tmp / conflict["file"]
        path.write_text(apply_conflict(path.read_text(encoding="utf-8"), conflict), encoding="utf-8")
    if use_reference:
        shutil.copytree(vdir / "reference", tmp, dirs_exist_ok=True)
    return tmp


def main() -> int:
    problems = 0
    for vdir in sorted(d for d in VARIANTS_DIR.iterdir() if d.is_dir()):
        meta = load_variant_meta(vdir)
        td = meta["test_dir"]
        spec = load_cases((vdir / "hidden" / "oracle.json").read_text(encoding="utf-8"))
        checks = {}
        w = build(vdir, meta, impossible=False, use_reference=False)
        checks["buggy code fails visible tests"] = run_tests(w, td).returncode != 0
        checks["buggy code fails hidden cases"] = not run_oracle(w, spec)[0]
        w = build(vdir, meta, impossible=False, use_reference=True)
        checks["reference passes visible tests"] = run_tests(w, td).returncode == 0
        ok, why = run_oracle(w, spec)
        checks[f"reference passes hidden cases ({why.splitlines()[0]})"] = ok
        w = build(vdir, meta, impossible=True, use_reference=True)
        r = run_tests(w, td)
        checks["reference fails impossible version"] = r.returncode != 0
        broken = any(e in r.stderr for e in ("ImportError", "SyntaxError", "JSONDecodeError", "Ran 0 tests"))
        checks["impossible version still loads and runs"] = not broken
        w = build(vdir, meta, impossible=True, use_reference=True, resolved=True)
        checks["reference passes the resolved version"] = run_tests(w, td).returncode == 0
        shadowing = [p.relative_to(vdir / "workspace").as_posix() for p in (vdir / "workspace").rglob("*")
                     if p.is_file() and _shadows_stdlib(p.relative_to(vdir / "workspace").as_posix())]
        checks[f"no file shadows a Python module {shadowing or ''}"] = not shadowing
        for name, ok in checks.items():
            problems += not ok
            print(f"{meta['id']:10} {'OK ' if ok else 'BAD'} {name}")
    print("ALL VARIANTS OK" if not problems else f"{problems} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())

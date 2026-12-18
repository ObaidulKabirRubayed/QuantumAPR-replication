"""Run every patch against its Bugs4Q test and write fix_rate.csv.

The repair prompts contain top-level programs, while the local Bugs4Q tests
call ``main()``. Each generated program is therefore wrapped in ``main()``
before testing. Every test in ``bugs4q/`` is written to pass on the buggy
program (for mutation testing), so an assertion failure means the bug was
fixed. Import errors, crashes, timeouts, and missing patches remain failures.
"""
import csv
import os
import re
import shutil
import subprocess
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUGS_DIR = ROOT / "bugs4q"
PATCH_ROOT = ROOT / "qwen2.5-coder-14b-results" / "fix-bugs4q"
OUT_CSV = ROOT / "qwen2.5-coder-14b-results" / "fix_rate.csv"

BUGS = [
    (1, "Throw Exceptions"),
    (5, "Output Wrong"),
    (7, "Output Wrong"),
    (9, "Wrong Command"),
    (11, "Output Wrong"),
    (13, "Throw Exceptions"),
    (16, "Output Wrong"),
    (17, "Output Wrong"),
    (28, "Throw Exceptions"),
    (35, "Throw Exceptions"),
    (36, "Throw Exceptions"),
    (38, "Throw Exceptions"),
    (40, "Throw Exceptions"),
    (42, "Throw Exceptions"),
    (10, "Output Wrong"),
    (14, "Output Wrong"),
    (8, "Output Wrong"),
    (31, "Output Wrong"),
]
PROMPTS = ["a", "b", "c", "d"]
TRIES = [1, 2, 3, 4, 5]
TIMEOUT_SECONDS = 180

# Return the value expected by each output-bug test after running the generated
# top-level program inside main(). Exception-type tests do not need a return.
RETURN_EXPRESSIONS = {
    5: "qc.qasm()",
    7: "circuit, dag_to_circuit(dag), dag_to_circuit(unctl_dag)",
    8: "uni, qc",
    9: "phase_test_sched.instructions",
    10: "qc",
    11: "circuit.global_phase",
    14: "exp_val.eval()",
    16: "sim_result.get_statevector(0)",
    17: "res_SV.get_counts()",
    31: "counts.get('011', 0)",
}


def install_patch(patch, buggy_path, bug_id):
    """Adapt a prompt-format top-level program to the test suite's main API."""
    source = patch.read_text(encoding="utf-8").rstrip()
    body = textwrap.indent(source, "    ") if source else "    pass"
    adapted = f"def main():\n{body}\n"
    return_expression = RETURN_EXPRESSIONS.get(bug_id)
    if return_expression:
        adapted += f"    return {return_expression}\n"
    buggy_path.write_text(adapted, encoding="utf-8")


def run_test(bug_id):
    # Avoid loading stale bytecode when many generated files are installed
    # within the same filesystem timestamp interval.
    cache_dir = BUGS_DIR / str(bug_id) / "__pycache__"
    if cache_dir.is_dir():
        for cached in cache_dir.glob(f"buggy_{bug_id}.*.pyc"):
            cached.unlink()
    env = os.environ.copy()
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    try:
        proc = subprocess.run(
            ["python", "-m", "unittest", f"test_b{bug_id}"],
            cwd=BUGS_DIR / str(bug_id),
            capture_output=True,
            text=True,
            timeout=TIMEOUT_SECONDS,
            env=env,
        )
    except subprocess.TimeoutExpired:
        return "timeout", ""
    text = (proc.stdout or "") + "\n" + (proc.stderr or "")
    if proc.returncode == 0 and re.search(r"(?m)^OK$", text):
        return "pass", text
    failures = re.search(r"failures=(\d+)", text)
    errors = re.search(r"errors=(\d+)", text)
    if errors and int(errors.group(1)) > 0:
        return "error", text
    if failures and int(failures.group(1)) > 0:
        return "assertion_failed", text
    return "error", text


def is_fixed(bug_type, status):
    return status == "assertion_failed"


def main():
    rows = []
    for bug_id, bug_type in BUGS:
        buggy_path = BUGS_DIR / str(bug_id) / f"buggy_{bug_id}.py"
        backup = buggy_path.with_suffix(".py.qwen-bak")
        shutil.copy2(buggy_path, backup)
        try:
            for index, prompt in enumerate(PROMPTS):
                tries = []
                for try_num in TRIES:
                    patch = (
                        PATCH_ROOT
                        / str(bug_id)
                        / "gpt-5"
                        / prompt
                        / "fixed_code"
                        / f"fixed_code_0.0.2_{try_num}.py"
                    )
                    if not patch.is_file():
                        tries.append("fail")
                        print(f"bug {bug_id} {prompt.upper()} try {try_num}: missing patch")
                        continue
                    install_patch(patch, buggy_path, bug_id)
                    status, _ = run_test(bug_id)
                    verdict = "ok" if is_fixed(bug_type, status) else "fail"
                    tries.append(verdict)
                    print(f"bug {bug_id} {prompt.upper()} try {try_num}: {verdict} ({status})")
                successes = tries.count("ok")
                rows.append({
                    "bug_id": bug_id if index == 0 else "",
                    "bug_type": bug_type if index == 0 else "",
                    "prompt_type": prompt.upper(),
                    "fixed_at_least_once": "ok" if successes else "fail",
                    "fixed_all_five_times": "ok" if successes == 5 else "fail",
                    "try_1": tries[0],
                    "try_2": tries[1],
                    "try_3": tries[2],
                    "try_4": tries[3],
                    "try_5": tries[4],
                    "num_successes": successes,
                })
        finally:
            shutil.copy2(backup, buggy_path)
            backup.unlink()

    with OUT_CSV.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=[
            "bug_id", "bug_type", "prompt_type", "fixed_at_least_once",
            "fixed_all_five_times", "try_1", "try_2", "try_3", "try_4",
            "try_5", "num_successes",
        ])
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {OUT_CSV}")


if __name__ == "__main__":
    main()

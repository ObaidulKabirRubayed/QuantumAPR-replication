"""Run each Qwen patch and the Bugs4Q fixed program, then compare them.

Both files are executed as scripts. A patch matches when it finishes without an
exception and its printed output, plus any circuit named qc or circuit, is the
same as fixed_<id>.py. Programs that print shot counts can differ because the
simulator is random.
"""
import csv
import subprocess
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIXED_ROOT = ROOT / "original-bugs4q"
PATCH_ROOT = ROOT / "qwen2.5-coder-14b-results" / "fix-bugs4q"
OUT_CSV = ROOT / "qwen2.5-coder-14b-results" / "behavior_compare.csv"
RUNNER = ROOT / "qwen2.5-coder-14b-results" / "_run_one.py"

BUGS = [1, 5, 7, 8, 9, 10, 11, 13, 14, 16, 17, 28, 31, 35, 36, 38, 40, 42]
PROMPTS = ["a", "b", "c", "d"]
TRIES = [1, 2, 3, 4, 5]
TIMEOUT_SECONDS = 120

RUNNER.write_text(textwrap.dedent("""\
    import sys
    import traceback
    from pathlib import Path

    path = sys.argv[1]
    namespace = {"__name__": "__main__"}
    stdout_parts = []

    class Capture:
        def write(self, text):
            stdout_parts.append(text)
        def flush(self):
            pass

    old_stdout = sys.stdout
    sys.stdout = Capture()
    status = "ok"
    try:
        exec(compile(Path(path).read_text(encoding="utf-8"), path, "exec"), namespace)
    except SystemExit:
        status = "ok"
    except Exception:
        status = "error"
        traceback.print_exc(file=old_stdout)
    finally:
        sys.stdout = old_stdout

    print("STATUS", status)
    print("---STDOUT---")
    print("".join(stdout_parts).strip())
    print("---OBJECTS---")
    for name in ("qc", "circuit"):
        if name in namespace:
            print(name + "=" + str(namespace[name]))
"""), encoding="utf-8")


def execute(path):
    try:
        proc = subprocess.run(
            ["python", str(RUNNER), str(path)],
            capture_output=True,
            text=True,
            timeout=TIMEOUT_SECONDS,
        )
    except subprocess.TimeoutExpired:
        return "timeout", "", ""
    text = proc.stdout or ""
    status = "error"
    for line in text.splitlines():
        if line.startswith("STATUS "):
            status = line.split(" ", 1)[1].strip()
            break
    stdout = ""
    objects = ""
    if "---STDOUT---" in text and "---OBJECTS---" in text:
        stdout, objects = text.split("---STDOUT---", 1)[1].split("---OBJECTS---", 1)
    return status, stdout.strip(), objects.strip()


def main():
    fixed_cache = {}
    rows = []
    for bug_id in BUGS:
        fixed_path = FIXED_ROOT / str(bug_id) / f"fixed_{bug_id}.py"
        fixed_cache[bug_id] = execute(fixed_path)
        fixed_status, fixed_out, fixed_obj = fixed_cache[bug_id]
        print(f"fixed {bug_id}: {fixed_status}")
        for prompt in PROMPTS:
            for try_num in TRIES:
                patch = (
                    PATCH_ROOT / str(bug_id) / "gpt-5" / prompt
                    / "fixed_code" / f"fixed_code_0.0.2_{try_num}.py"
                )
                if not patch.is_file():
                    status, out, obj = "missing", "", ""
                else:
                    status, out, obj = execute(patch)
                same = (
                    status == "ok"
                    and fixed_status == "ok"
                    and out == fixed_out
                    and obj == fixed_obj
                )
                verdict = "same" if same else "different"
                print(f"bug {bug_id} {prompt.upper()} try {try_num}: {verdict} (patch {status})")
                rows.append({
                    "bug_id": bug_id,
                    "prompt_type": prompt.upper(),
                    "try": try_num,
                    "verdict": verdict,
                    "patch_status": status,
                    "fixed_status": fixed_status,
                })

    with OUT_CSV.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=[
            "bug_id", "prompt_type", "try", "verdict",
            "patch_status", "fixed_status",
        ])
        writer.writeheader()
        writer.writerows(rows)
    same_count = sum(row["verdict"] == "same" for row in rows)
    print(f"{same_count}/{len(rows)} patches behaved like the fixed program")
    print(f"Wrote {OUT_CSV}")


if __name__ == "__main__":
    main()

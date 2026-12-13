# Relication log: QuantumAPR on this machine

This is the pipeline followed on Ubuntu 24.04 under WSL2 (x86_64), with the changes that differ from the upstream README. Commands after `make uc` run inside the container, at the `[root /src]` prompt. `/src` is not a folder in the git repo. Docker mounts the repository root at `/src`.

Published repair scores are already in `apr-bugs4q/result/`. Regenerating them needs the mutation jobs and a model API. This run uses the bundled `bugs4q/` programs and is aimed at a free model instead of GPT-5.

## Status

| Step | State |
|---|---|
| Docker image `python3.9` for `linux/amd64` | Built |
| Container `qmutpy-exp` and Qiskit checks | Passed |
| Execute bundled Bugs4Q programs | Finished in 4m 40s |
| Select target programs | 12 programs (all throw-exception) |
| QMutPy clone and operator list | Usable |
| `mutation-operators.csv` | Missing; job generation stopped here |
| Parallel mutation | Not started |
| Prompts and model repair | Not started |

## 1. Run from Ubuntu, not PowerShell

`make` is not installed in Windows PowerShell. The first `make b` failed with `The term 'make' is not recognized`.

```bash
wsl -d Ubuntu-24.04
cd ~/work/repo/QuantumAPR-replication
```

GNU Make 4.3 and Docker 29.6.1 are available in this Ubuntu. `uname -m` is `x86_64`.

## 2. Build an amd64 image

The Dockerfile was pinned to `linux/arm64` for the authors' Apple M2. On this machine that produced `exec /bin/sh: exec format error` at `RUN chmod -R +x /src`.

Change the first line of `Dockerfile` from:

```dockerfile
FROM --platform=linux/arm64 python:3.9
```

to:

```dockerfile
FROM --platform=linux/amd64 python:3.9
```

That change is already in this working copy. Build only the image, and wait for it to finish (about 12 minutes here):

```bash
make b
```

Do not paste `make uc` on the same line. If the build fails, `make uc` still runs and then tries to pull an image named `python3.9` from Docker Hub (`pull access denied`). That name is the local image created by the build, not a registry login problem.

`RUN chmod` is a Dockerfile instruction. Typing it in the shell returns `RUN: command not found`.

## 3. Start the container

```bash
make uc
```

This starts container `qmutpy-exp` and opens a root shell. The prompt `[root /src]` means you are inside the container, looking at the repo root.

## 4. Check Qiskit

```bash
python check/check_circuit.py
python check/check_aqua.py
```

Observed results:

- `Measurement Reults: {'0': 482, '1': 542}` in about 5 seconds. The README's `{'1': 540, '0': 484}` is another sample of 1024 shots.
- `[1, 2, -3]` in about 7 seconds. The README's `[1, -2, 3]` is another valid solution of the same 3-SAT instance.

NumPy warnings that the smallest subnormal float is zero are harmless on this platform.

## 5. Run the bundled Bugs4Q programs

`python 01_execute_all_bugs4q.py --original` looks for `/src/original-bugs4q`. That folder is not in the clone. The README expects you to download the Bugs4Q `qiskit` tree and rename it. The script still wrote `original_execution_results.csv` with every program missing. Ignore that file.

The programs the rest of this repo mutates are already in `bugs4q/`. From the container:

```bash
cd /src/test-bugs4q
python 01_execute_all_bugs4q.py
```

Leave it until it prints:

```text
Execution Reuslts are saved at /src/test-bugs4q/execution_results.csv.
```

The completed run took 4 minutes 40 seconds. Tracebacks, `FAILED` tests, `DeprecationWarning`, and missing modules (`qiskit_machine_learning`, `qiskit_experiments`, `qiskit_aer`) are the outcomes being recorded. Do not edit the buggy programs to silence them.

The CSV is written only after all 42 programs finish. An earlier attempt was stopped with Ctrl+C on program 21, during a slow transpile. That attempt did not replace `execution_results.csv`. A rerun does not need a cleanup of that interrupt.

Then:

```bash
python 02_extract_target_qps.py
```

This run:

- Condition 1 (buggy errors, fixed succeeds): 12
- Condition 2 (both run, only the buggy test fails): 0
- Combined: 12, written to `test-bugs4q/extracted_results.csv`

The README's 13 + 10 = 23 came from the original dataset. On this Qiskit install many fixed-version tests also fail, so those programs are excluded. Later steps can use these 12.

## 6. Install QMutPy

Still inside the container:

```bash
rm -rf /src/qmutpy
git clone https://github.com/danielfobooss/mutpy.git /src/qmutpy
cd /src/qmutpy
git checkout 13ab3845b26a18510bf3e0bddd529187f0b86b7
python setup.py install
/src/qmutpy/bin/mut.py -l
```

`git checkout` of that commit prints a detached-HEAD note. That is expected.

`setup.py install` ends with `ModuleNotFoundError: No module named 'pkg_resources'`. That happens while writing package metadata, after the operator modules have been copied. `mut.py -l` still lists the quantum operators QGD, QGI, QGR, QMD, and QMI, so the tool is usable. Do not rebuild the image for this.

## 7. Create mutation jobs

The job script's default operator file, `mutate-bugs4q/mutation-operators.csv`, is not in the repository. Its default subject file, `extracted_results_for_limited_mutation.csv`, is also absent. Running it with only the subjects path fails with:

```text
[ERROR] /src/mutate-bugs4q/mutation-operators.csv does not exist or is not a file!
```

The script skips the CSV header and reads the operator code from the second column, and the bug id from the first column of the subjects file.

Create `/src/mutate-bugs4q/mutation-operators.csv` with a header and the operators `mut.py -l` printed. The second column is the only one the job generator uses:

```csv
name,id
arithmetic operator deletion,AOD
arithmetic operator replacement,AOR
assignment operator replacement,ASR
break continue replacement,BCR
conditional operator deletion,COD
conditional operator insertion,COI
constant replacement,CRP
decorator deletion,DDL
exception handler deletion,EHD
exception swallowing,EXS
hiding variable deletion,IHD
overriding method deletion,IOD
overridden method calling position change,IOP
logical connector replacement,LCR
logical operator deletion,LOD
logical operator replacement,LOR
quantum gate deletion,QGD
quantum gate insertion,QGI
quantum gate replacement,QGR
quantum measurement deletion,QMD
quantum measurement insertion,QMI
relational operator replacement,ROR
super calling deletion,SCD
super calling insert python,SCI
slice index remove,SIR
```

Then:

```bash
cd /src/mutate-bugs4q
python 01_create_qmutpy_jobs.py \
  --quantum_subjects_file_path /src/test-bugs4q/extracted_results.csv \
  --quantum_mutation_operators_file_path /src/mutate-bugs4q/mutation-operators.csv
```

The script prints a `nohup parallel ...` command. Run that command and watch it with:

```bash
tail -f /src/mutate-bugs4q/qiskit-aqua-jobs.txt-gnu-parallel-jobs.txt.log
```

This is the long step: one job per selected program per operator, in parallel across `nproc`. Plan on a few hours. When it finishes:

```bash
python 03_summurize_mutates_results.py
```

That writes `bugs4q-all-mutation-operators.csv`. The repository already contains an older copy of mutation logs and that summary from the authors. A new run overwrites per-bug outputs under `mutate-bugs4q/bugs4q/`.

## 8. Build prompts

```bash
cd /src/apr-bugs4q
cp /src/mutate-bugs4q/bugs4q-all-mutation-operators.csv .
python 01_make_mutation_report.py
python 02_make_prompt.py
```

Prompt files for template `0.0.2`:

| File | Contents |
|---|---|
| `prompt_a.txt` | S, buggy program |
| `prompt_b.txt` | S+D, plus description |
| `prompt_c.txt` | S+D+M, plus mutation analysis |
| `prompt_d.txt` | S+M |

## 9. Repair with a free model instead of GPT-5

Do this after the image is built. The image does not install an OpenAI client, and the model call is not part of `make b`.

`apr-bugs4q/04_fix_program_using_gpt-5.py` calls OpenAI's Responses API with `model="gpt-5"`. `05_extract_log.py` then reads:

```text
response["output"][1]["content"][0]["text"]
```

and looks for a ` ```python ` block and a `fix_description:` line.

For a free hosted model, use Gemini 2.5 Flash with a key from Google AI Studio. Inside the container:

```bash
pip install google-genai
export GEMINI_API_KEY=...
```

Replace the `client.responses.create(...)` call so it sends the same system prompt and the same user prompt file, then save the returned text in that JSON shape. Leave `05_extract_log.py` unchanged.

The script as written repairs bug ids 1, 5, 7, 9, 11, 13, 16, 17, 28, 35, 36, 38, 40, and 42, four prompts each. Five tries is 280 calls, one after another. A free daily quota may stop the run partway; continue the remaining try numbers later. This will not reproduce the GPT-5 cells in `apr-bugs4q/result/fix_rate.csv`. That file also includes bugs 8, 10, 14, and 31, which the script does not call.

```bash
python 04_fix_program_using_gpt-5.py 1
python 05_extract_log.py 1
```

Repeat both for try numbers 2 through 5. Nothing in the README writes `fix_rate.csv`. After extraction, each candidate still has to be run against the Bugs4Q tests and marked ok or fail.

## What not to rerun

- `make b` unless the Dockerfile or the pinned requirements change. The image already exists.
- `01_execute_all_bugs4q.py --original` until `original-bugs4q/` exists.
- A second full Bugs4Q execution unless you want a fresh `execution_results.csv`. The current one is complete.

# Ablation: Corrected QGR Mutation Operator (gpt-oss-120b)

This folder is an addition to the replication. It does not modify any of the
original replication results in the rest of the repository.

## What changed and why

qmutpy's QGR (quantum gate replacement) operator decides which gates may
replace each other in `QuantumGateReplacement.equivalent_gates()`
(`qmutpy/mutpy/operators/qgates.py`). At the pinned commit `13ab384`, two gates
were treated as equivalent whenever their `QuantumCircuit` methods had the same
number of required arguments. That count mixes qubit arguments with rotation
parameters, so, for example, `rx(theta, q)` and `cx(control, target)` both take
two arguments and were considered interchangeable.

The fix groups gates by **(number of qubits, number of parameters)** and only
allows replacements within the same group:

| Group (qubits, params) | Gates |
|---|---|
| (1, 0) | h, x, y, z, s, sdg, t, tdg, sx, i, id, iden |
| (1, 1) | rx, ry, rz, p, u1 |
| (1, 2) | r, u2 |
| (1, 3) | u, u3 |
| (2, 0) | cx, cy, cz, ch, csx, swap, iswap, dcx |
| (2, 1) | crx, cry, crz, cp, cu1, rxx, ryy, rzz, rzx |
| (3, 0) | ccx, cswap |

The change is stored as `qmutpy-qgr-fix.patch` (applies to qmutpy commit
`13ab3845b26a18510bf3e0bddd529187f0b86b7`).

## Scope

- Bugs: the 9 repair targets that have QGR mutants: 1, 7, 13, 16, 17, 36, 38, 40, 42.
- Prompts: only C (S+D+M) and D (S+M). Prompts A and B contain no mutation
  analysis, so they are unaffected.
- Model: gpt-oss-120b, 5 runs per bug and prompt (90 repairs).
- Evaluation: `scripts/06_make_fix_rate.py`, identical to the main
  `gpt-oss-120b-results/06_make_fix_rate.py` evaluator except for the bug/prompt
  lists and paths.

Only the QGR rows changed. All other operators' mutation results and the
non-QGR entries of every mutation report are identical to the original run.

## Results

QGR mutants per bug, and successful repairs out of 5 runs for gpt-oss-120b.
"Original" is `gpt-oss-120b-results/fix_rate.csv`; "Fixed" is
`gpt-oss-120b-results/fix_rate.csv` in this folder.

| Bug | QGR mutants, original | QGR mutants, fixed operator | C original | C fixed | D original | D fixed |
|---|---|---|---|---|---|---|
| 1 | 25 (6 killed, 19 survived) | 8 (1 killed, 7 survived) | 4/5 | 5/5 | 2/5 | 4/5 |
| 7 | 36 (2 killed, 32 survived, 2 timeout) | 25 (3 killed, 22 survived) | 1/5 | 0/5 | 4/5 | 0/5 |
| 13 | 10 (10 survived) | 11 (11 survived) | 5/5 | 5/5 | 4/5 | 5/5 |
| 16 | 62 (20 killed, 38 survived, 4 timeout) | 39 (1 killed, 38 survived) | 0/5 | 0/5 | 1/5 | 0/5 |
| 17 | 10 (10 timeout) | 11 (1 killed, 10 timeout) | 0/5 | 0/5 | 1/5 | 0/5 |
| 36 | 23 (23 survived) | 15 (15 survived) | 3/5 | 4/5 | 4/5 | 5/5 |
| 38 | 23 (1 survived, 22 timeout) | 18 (1 survived, 17 timeout) | 0/5 | 0/5 | 2/5 | 0/5 |
| 40 | 53 (1 survived, 52 timeout) | 51 (4 survived, 47 timeout) | 0/5 | 0/5 | 0/5 | 0/5 |
| 42 | 212 (56 survived, 156 timeout) | 167 (11 survived, 156 timeout) | 0/5 | 0/5 | 0/5 | 2/5 |
| **Total** | | | **13/45** | **14/45** | **18/45** | **16/45** |

## Folder layout

The layout mirrors the repository root, so each file here is the ablation
counterpart of the file at the same path in the main replication.

```text
ablation-qgr-fix/
├── README.md
├── qmutpy-qgr-fix.patch
├── mutate-bugs4q/
│   ├── bugs4q/{bug_id}/QGR/                    # regenerated QGR mutants
│   └── bugs4q-all-mutation-operators.csv       # original CSV with the 9 bugs' QGR rows replaced
├── apr-bugs4q/
│   ├── mutation_report/{bug_id}/report.yaml
│   └── fix-bugs4q/{bug_id}/prompt/
│       ├── prompt_content.txt                  # only "Mutation Analysis Result" differs
│       └── 0.0.2/prompt_{c,d}.txt
├── gpt-oss-120b-results/
│   ├── fix-bugs4q/{bug_id}/gpt-5/{c,d}/        # log, result, fixed_code, fix_description
│   ├── all-answer-text/
│   └── fix_rate.csv
└── scripts/                                    # ablation copies of the pipeline scripts
    ├── 01_make_mutation_report.py
    ├── 02_make_prompt.py
    ├── 04_fix_program_using_gpt-oss-120.py
    ├── 05_extract_log_gpt_oss_120b.py
    └── 06_make_fix_rate.py
```

The `gpt-5/` directory level is kept from the original pipeline's layout so the
same extraction and evaluation code works unchanged; the outputs are from
gpt-oss-120b.

## Reproducing

All scripts in `scripts/` read and write only inside `ablation-qgr-fix/`, so
they never overwrite the original replication results. Run inside the
reproduction container (`make uc`, see the main README).

1. Apply the operator fix to qmutpy and reinstall it:

   ```bash
   [root /src/qmutpy] patch -p1 < /src/ablation-qgr-fix/qmutpy-qgr-fix.patch
   [root /src/qmutpy] python setup.py install
   ```

2. Regenerate the QGR mutants for the 9 bugs into this folder:

   ```bash
   [root /src] for b in 1 7 13 16 17 36 38 40 42; do
     OUT=/src/ablation-qgr-fix/mutate-bugs4q/bugs4q/$b/QGR
     rm -rf "$OUT" && mkdir -p "$OUT"
     python /src/mutate-bugs4q/02_run_qmutpy.py --quantum_framework_root_path /src/bugs4q \
       --bug_id $b --mutation_operator QGR \
       --yaml_report_output_file "$OUT/data.yaml" --csv_report_output_file "$OUT/data.csv" \
       >> "$OUT/log.txt" 2>&1
   done
   ```

3. Build the ablation mutation CSV by overlaying the new QGR results on the
   original mutant tree:

   ```bash
   [root /src] cp -R mutate-bugs4q/bugs4q /tmp/bugs4q-qgr-fix
   [root /src] for b in 1 7 13 16 17 36 38 40 42; do
     rm -rf /tmp/bugs4q-qgr-fix/$b/QGR
     cp -R ablation-qgr-fix/mutate-bugs4q/bugs4q/$b/QGR /tmp/bugs4q-qgr-fix/$b/QGR
   done
   [root /src] python mutate-bugs4q/03_summurize_mutates_results.py \
     --exps_dirs /tmp/bugs4q-qgr-fix \
     --output_file ablation-qgr-fix/mutate-bugs4q/bugs4q-all-mutation-operators.csv
   ```

4. Regenerate the mutation reports, then paste each new `report.yaml` into the
   `# Mutation Analysis Result` section of
   `apr-bugs4q/fix-bugs4q/{bug_id}/prompt/prompt_content.txt` in this folder,
   and build prompts C and D:

   ```bash
   [root /src] python ablation-qgr-fix/scripts/01_make_mutation_report.py
   [root /src] python ablation-qgr-fix/scripts/02_make_prompt.py
   ```

5. Run gpt-oss-120b five times and extract the answers (requires access to the
   Azure AI Foundry deployment configured in the script):

   ```bash
   [root /src] for i in 1 2 3 4 5; do
     python ablation-qgr-fix/scripts/04_fix_program_using_gpt-oss-120.py $i
     python ablation-qgr-fix/scripts/05_extract_log_gpt_oss_120b.py $i
   done
   ```

6. Evaluate the repairs:

   ```bash
   [root /src] python ablation-qgr-fix/scripts/06_make_fix_rate.py
   ```

LLM outputs in step 5 vary between runs, so a fresh run will not reproduce
`fix_rate.csv` exactly; the saved logs in `gpt-oss-120b-results/fix-bugs4q/`
are the outputs reported here. To re-derive the reported numbers without calling
the model, skip step 4's prompt generation and step 5's model call, and run only
`05_extract_log_gpt_oss_120b.py` (for runs 1–5) and `06_make_fix_rate.py` on
the saved logs. Given the saved inputs, steps 3, 4 and 5's extraction reproduce
the saved CSV, reports, prompts and extracted answers byte-for-byte.

# Steps

Run these in order. Steps 1–2 are in Ubuntu. From step 3 on, the prompt must be `[root /src]` inside the container. `/src` is the repo root inside Docker.

1. Enter the project in Ubuntu, not PowerShell.

```bash
wsl -d Ubuntu-24.04
cd ~/work/repo/QuantumAPR-replication
```

2. Confirm `Dockerfile` line 1 is `FROM --platform=linux/amd64 python:3.9`. The image is already built. Skip this if `make b` already succeeded.

```bash
make b
```

Wait until you see `Image python3.9 Built`.

3. Start the container and open its shell.

```bash
make uc
```

Stop when the prompt is `[root /src]`.

4. Check Qiskit.

```bash
python check/check_circuit.py
python check/check_aqua.py
```

Pass: a counts dict such as `{'0': 482, '1': 542}`, then a 3-number list such as `[1, 2, -3]`. NumPy subnormal warnings are fine.

5. Run the bundled Bugs4Q programs. Do not use `--original`.

```bash
cd /src/test-bugs4q
python 01_execute_all_bugs4q.py
```

Wait for `Execution Reuslts are saved at /src/test-bugs4q/execution_results.csv`. Tracebacks during the run are expected. This already finished in 4m 40s. Skip if that file is from the completed run.

6. Keep the programs that qualify.

```bash
python 02_extract_target_qps.py
```

This run printed condition 1 = 12, condition 2 = 0, combined = 12. Output: `extracted_results.csv`.

7. Install QMutPy.

```bash
rm -rf /src/qmutpy
git clone https://github.com/danielfobooss/mutpy.git /src/qmutpy
cd /src/qmutpy
git checkout 13ab3845b26a18510bf3e0bddd529187f0b86b7
python setup.py install
/src/qmutpy/bin/mut.py -l
```

Pass: the list includes QGD, QGI, QGR, QMD, QMI. The `pkg_resources` error at the end of `setup.py` does not block this.

8. Create the missing operator file `mutate-bugs4q/mutation-operators.csv`. Header plus operator code in column 2:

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

9. Build the mutation job list.

```bash
cd /src/mutate-bugs4q
python 01_create_qmutpy_jobs.py --quantum_subjects_file_path /src/test-bugs4q/extracted_results.csv --quantum_mutation_operators_file_path /src/mutate-bugs4q/mutation-operators.csv
```

10. Run the `nohup parallel ...` command the script prints. Watch it with:

```bash
tail -f /src/mutate-bugs4q/qiskit-aqua-jobs.txt-gnu-parallel-jobs.txt.log
```

11. Summarize mutations.

```bash
python 03_summurize_mutates_results.py
```

Pass: `bugs4q-all-mutation-operators.csv` exists.

12. Build prompts.

```bash
cd /src/apr-bugs4q
cp /src/mutate-bugs4q/bugs4q-all-mutation-operators.csv .
python 01_make_mutation_report.py
python 02_make_prompt.py
```

13. Point `apr-bugs4q/04_fix_program_using_gpt-5.py` at the free model. Install the client in the container, export the key, and save each reply as JSON with the text at `output[1].content[0].text` so `05_extract_log.py` can read it. No new Docker build.

```bash
pip install google-genai
export GEMINI_API_KEY=your-key
python 04_fix_program_using_gpt-5.py 1
python 05_extract_log.py 1
```

Repeat the last two commands for try numbers 2, 3, 4, and 5.

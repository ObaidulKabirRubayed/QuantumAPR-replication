# Leveraging Mutation Analysis for LLM-based Automated Quantum Program Repair

# Experimental Environment

## Hardware

### Model Information

- Model: MacBook Pro

### CPU

- Processor: AMD64
- Number of Cores: 8
- Logical Processors: 8

### GPU

- RYZEN 9 8 GB

## Software

### OS

```bash
$ sw_vers
ProductName:        Windows
ProductVersion:     14.6.1
BuildVersion:       23G93

```

### Framework

Qiskit is installed on top of a Python 3.9 base image.

Qiskit-related package versions are as follows:

```bash
$ pip list | grep qiskit
> qiskit-aer                    0.10.0
> qiskit-aqua                   0.9.5
> qiskit-ignis                  0.7.1
> qiskit-sphinx-theme           1.12.1
> qiskit-terra                  0.20.0

```

For more details, refer to the `Dockerfile` and `docker-compose.yml`.

Note: Docker itself must be installed manually.

### Modifications from the Original Reproduction Package

This repository is based on the reproduction package of [Fortunato et al.’s study](https://github.com/jose/qmutpy-experiments/tree/master).

We attempted to recreate their Python and Qiskit environment using their shell scripts, but it was not possible to reproduce the exact same setup. Because of this, we made several major modifications:

Main changes:

- Reorganized the environment to use Docker and Docker Compose to ensure reproducibility.
- Updated Qiskit-Aqua from 0.9.2 to 0.9.5. Aqua itself is deprecated, and older versions had difficult dependency issues.
- Updated Python from 3.7.0 to 3.9 due to package dependencies.
- Updated h5py from -3.2.1 to +3.8.0 due to runtime requirements.
- These packages do not need to be manually specified by the user. Installing `qiskit-aqua-0.9-requirements.txt` will automatically install all required packages with fixed versions.

# Experimental Steps

# 1. Build Docker Image and Start Container

After cloning this repository, build the Docker image using the recipe defined in the Makefile.

After the build, two shell scripts are executed: (1) a script that clones `qiskit-aqua/` and `qmutpy/` into the top-level directory, and (2) a script that installs the required Python modules via pip.

```bash
make b
```

After building, start the Docker container and enter its shell with the following command:

```bash
make uc
```

# 2. Verify Qiskit Operation

Once inside the container shell, run a simple script to check that Qiskit is working properly.

```bash
[root /src] python check/check_circuit.py
> Measurement Results: {'1': 540, '0': 484}
```

```bash
[root /src] python check/check_aqua.py
> [1, -2, 3]
```

# 3. Benchmark - Bugs4Q

Save Bugs4Q in the root of the project.

Download the directory from https://github.com/Z-928/Bugs4Q-Framework/tree/main/qiskit.

Rename the downloaded directory from `qiskit` to `original-bugs4Q`.

Inside the container, the directory structure should look like this:

```
/src
├─ original-bugs4q
├...├─1
├...├─...
├...└─42
├...

```

## 3.1. Identifying Target Programs

```bash
[root /src/test-bugs4q] python 01_execute_all_bugs4q.py --original
[root /src/test-bugs4q] python 02_extract_target_qps.py --original
```

> Using the --original flag allows identification of target programs from the original Bugs4Q dataset.
>
> Note that the test code differs between `original-bugs4q` and `bugs4q`.

Running the commands above saves the execution and test results of each Bugs4Q program into CSV files:

- Executing `01_execute_all_bugs4q.py` generates `original_execution_results.csv`, which contains the execution results (e.g., Success, Error) for all 42 programs.
- Executing `02_extract_target_qps.py` generates `original_extracted_results.csv`, which contains only the programs that meet the selection criteria (target programs):
  - **Condition 1**: Buggy QP throws an error (tests not required) → Throw exception type bug.
  - **Condition 2**: Buggy QP runs successfully but fails the test → Output wrong type bug.
  - Results as of 2025/09/10:
    - `sum(condition1)=13` : 13 throw-exception-type buggy QPs are eligible for the experiment.
    - `sum(condition2)=10` : 10 output-wrong-type buggy QPs are eligible for the experiment.
  - **Total**: 23 target QPs.

## 3.2. Installing the Mutation Tool

If `qmutpy` is not installed, clone it under the `src/` directory:

```bash
QMUTPY_DIR="/src/qmutpy"
# Remove any previous file and directory
rm -rf "$QMUTPY_DIR"
git clone https://github.com/danielfobooss/mutpy.git "$QMUTPY_DIR"
cd "$QMUTPY_DIR"
git checkout 13ab3845b26a18510bf3e0bddd529187f0b86b7
```

```bash
[root /src/qmutpy] python setup.py install
```

After installation, verify that the quantum mutation operators are available.

```text
[root /src/qmutpy] /src/qmutpy/bin/mut.py -l
Standard mutation operators:
 - AOD - arithmetic operator deletion
 - AOR - arithmetic operator replacement
 - ASR - assignment operator replacement
 - BCR - break continue replacement
 - COD - conditional operator deletion
 - COI - conditional operator insertion
 - CRP - constant replacement
 - DDL - decorator deletion
 - EHD - exception handler deletion
 - EXS - exception swallowing
 - IHD - hiding variable deletion
 - IOD - overriding method deletion
 - IOP - overridden method calling position change
 - LCR - logical connector replacement
 - LOD - logical operator deletion
 - LOR - logical operator replacement
 - QGD - quantum gate deletion
 - QGI - quantum gate insertion
 - QGR - quantum gate replacement
 - QMD - quantum measurement deletion
 - QMI - quantum measurement insertion
 - ROR - relational operator replacement
 - SCD - super calling deletion
 - SCI - super calling insert python
 - SIR - slice index remove
Experimental mutation operators:
 - CDI - classmethod decorator insertion
 - OIL - one iteration loop
 - RIL - reverse iteration loop
 - SDI - staticmethod decorator insertion
 - SDL - statement deletion
 - SVD - self variable deletion
 - ZIL - zero iteration loop
```

## 3.3. Generate Mutants

```bash
[root /src/mutate-bugs4q] python 01_create_qmutpy_jobs.py
```

This generates a text file containing jobs for mutation.
After execution, `qiskit-aqua-jobs.txt` will list all jobs.
The standard output will also display a parallel execution command like the following:

```bash
[root /src/mutate-bugs4q] nohup parallel --progress -j $(nproc) -a /src/mutate-bugs4q/qiskit-aqua-jobs.txt > /src/mutate-bugs4q/qiskit-aqua-jobs.txt-gnu-parallel-jobs.txt.log 2>&1 &
```

Running this command executes all mutation jobs in parallel.
Once finished, the results for each `bug_id` and `mutation_operator` will be saved under `mutate-bugs4q/bugs4q/{bug_id}/{mutation_operator}`.

To monitor the progress of the jobs during execution, run:

```bash
[root /src/mutate-bugs4q] tail -f /src/mutate-bugs4q/qiskit-aqua-jobs.txt-gnu-parallel-jobs.txt.log
```

After all jobs are complete, summarize the results into a single CSV file:

```bash
[root /src/mutate-bugs4q] python 03_summurize_mutates_results.py
```

This produces `bugs4q-all-mutation-operators.csv`, which contains the mutation results for all target programs.
Each row records the `mutation_operator` used for the program and the corresponding execution result.

# 4. Program Repair

Move to the directory for program repair:

```bash
cd /src/apr-bugs4q/
```

## 4.1 Summarizing Mutation Analysis Results

Summarize the mutation results obtained in Section 3 for each `bug_id`.
First, copy the mutation results CSV:

```bash
[root /src/apr-bugs4q] cp /src/mutate-bugs4q/bugs4q-all-mutation-operators.csv /src/apr-bugs4q/
```

Then, run the following script to generate a summary of mutation analysis results for each `bug_id`.
The results will be saved as `/src/apr-bugs4q/mutation_report/{bug_id}/report.yaml`.

```bash
[root /src/apr-bugs4q] python 01_make_mutation_report.py
```

## 4.2. Generating Prompts

Generate prompts for each `bug_id`:

```bash
[root /src/apr-bugs4q] python 02_make_prompt.py
```

- `fix-bugs4q/{bug_id}/prompt/prompt_content.txt`: A text file summarizing the elements that compose the prompt for each `bug_id`.
- `prompt_template/0.0.2/prompt_{a,b,c,d}.txt`: Four types of prompt templates.

Using these files, prompts for each `bug_id` are generated and saved as `fix-bugs4q/{bug_id}/prompt/0.0.2/prompt_{a,b,c,d}.txt`.

| file_name        | Prompt configuration        |
|------------------|-------------------|
| prompt_a.txt     | Prompt S        |
| prompt_b.txt     | Prompt S+D      |
| prompt_c.txt     | Prompt S+D+M    |
| prompt_d.txt     | Prompt S+M      |

## 4.3. Executing Program Repair

Use OpenAI’s GPT-5 via the API to perform program repair:

```bash
[root /src/apr-bugs4q] python 04_fix_program_using_gpt-5.py 1
```

By specifying which iteration of repair this is, the script sequentially applies program fixes for each `bug_id` using the corresponding prompts.

The API responses are saved in `fix-bugs4q/{bug_id}/gpt-5/{a,b,c,d}/log/log_0.0.2_{run_time}.txt`.

## 4.4. Collecting Repair Results

```bash
[root /src/apr-bugs4q] python 05_extract_log.py 1
```

By specifying the execution iteration, this script extracts only the answer portion from each log file’s API response.

- `all-answer-text/answer-text_bug-id_{bug_id}_pattern_{prompt_type}_run_{ITR_NUM}.txt`: Raw answer text extracted from JSON. The code and explanation are not yet separated.
- `fix-bugs4q/{bug_id}/gpt-5/{prompt_type}/result/result_{TEMPLATE_VER}_{ITR_NUM}.txt`: The extracted content is separated into `fixed_code` and `fix_description` within this file.

# 5. Summary of Repair and Evaluation Results

The CSV files already under `/src/apr-bugs4q/result/` are the authors'
published results. Do not overwrite them with results from an Ollama model.
Keep every model and parameter size in a separate directory at the repository
root, for example:

```text
qwen2.5-coder-results/       # Qwen 2.5 Coder 7B
qwen2.5-coder-14b-results/   # Qwen 2.5 Coder 14B
```

Use the model name, parameter size, quantization, and date in the directory
name when multiple configurations of the same model are tested.

## 5.1. Copying an Ollama Run from ISU Nova

The Nova project used for these runs is:

```text
/lustre/hdd/LAS/mcohen-lab/kabir/repo/model_quantumAPR
```

Create a model-specific destination in local WSL. The following example is for
Qwen 2.5 Coder 14B:

```bash
cd ~/work/repo/QuantumAPR-replication
RESULT_DIR=qwen2.5-coder-14b-results
mkdir -p "$RESULT_DIR/all-answer-text" "$RESULT_DIR/fix-bugs4q"

rsync -avP \
  'kabir@nova.its.iastate.edu:/lustre/hdd/LAS/mcohen-lab/kabir/repo/model_quantumAPR/all-answer-text/' \
  "$RESULT_DIR/all-answer-text/"

rsync -avP \
  'kabir@nova.its.iastate.edu:/lustre/hdd/LAS/mcohen-lab/kabir/repo/model_quantumAPR/fix-bugs4q/' \
  "$RESULT_DIR/fix-bugs4q/"
```

For 18 bugs, four prompt configurations, and five repetitions, verify that
both commands below report `360`:

```bash
find "$RESULT_DIR/all-answer-text" -type f -name 'answer-text_*.txt' | wc -l
find "$RESULT_DIR/fix-bugs4q" -type f \
  -path '*/fixed_code/fixed_code_0.0.2_*.py' | wc -l
```

Archive or rename the Nova output before running another model so the next run
cannot replace it.

## 5.2. Generating `fix_rate.csv`

The model returns the top-level program requested by the prompt, whereas the
local Bugs4Q tests call a `main()` function. The corrected
`06_make_fix_rate.py` wraps each candidate in `main()` during evaluation,
restores the original buggy file after every bug, and applies these verdicts:

- Throw-exception bug: the test's expected-exception assertion fails after the
exception is removed.
- Output-wrong or wrong-command bug: the test passes with the repaired output.
- Import error, runtime error, timeout, or missing patch: repair failure.

For another model directory, copy the corrected 14B evaluator and replace its
model-directory setting. For example:

```bash
RESULT_DIR=another-model-results
mkdir -p "$RESULT_DIR"
cp qwen2.5-coder-14b-results/06_make_fix_rate.py \
  "$RESULT_DIR/06_make_fix_rate.py"
sed -i "s/qwen2.5-coder-14b-results/$RESULT_DIR/g" \
  "$RESULT_DIR/06_make_fix_rate.py"
```

For the current 14B directory, the corrected evaluator is already present and
no copy is needed. Enter the reproduction container:

```bash
make uc
```

At the `[root /src]` prompt:

```bash
python qwen2.5-coder-14b-results/06_make_fix_rate.py
```

Allow all 360 evaluations to finish. The final message is:

```text
Wrote /src/qwen2.5-coder-14b-results/fix_rate.csv
```

The CSV records each bug and prompt, the five individual verdicts, whether at
least one repair succeeded, whether all five succeeded, and the number of
successful repairs. Keep this CSV inside the corresponding model directory.

An optional direct comparison with each Bugs4Q fixed program can be run with:

```bash
python qwen2.5-coder-14b-results/07_compare_with_fixed.py
```

This writes `behavior_compare.csv` in the same model directory. It is a
secondary diagnostic; `fix_rate.csv` is the primary repair summary.

## 5.3. Generating Explanation-Evaluation Results

Explanation evaluation uses only repetition 1 for every bug and prompt:

```text
MODEL_RESULTS/fix-bugs4q/{bug_id}/gpt-5/{a,b,c,d}/fix_description/
fixed_description_0.0.2_1.txt
```

For the 18-program run, this gives 72 explanations. Two raters independently
mark the following fields as `TRUE` or `FALSE`:

- Correctness of position, cause, and change
- Completeness of position, cause, and change
- Complexity of position, cause, and change

Save model-specific files without changing the authors' originals:

```text
MODEL_RESULTS/explanation_check_rater_A.csv
MODEL_RESULTS/explanation_check_rater_B.csv
MODEL_RESULTS/explanation_check.csv
```

The combined file uses the same columns as
`apr-bugs4q/result/explanation_check.csv`. The explanation ratings require
human judgment; `05_extract_log_qwen2.5-coder.py` only extracts the text and
does not assign these ratings.

The final model-specific result directory should therefore contain:

```text
MODEL_RESULTS/
├── all-answer-text/
├── fix-bugs4q/
├── fix_rate.csv
├── behavior_compare.csv                 # optional
├── explanation_check.csv
├── explanation_check_rater_A.csv
└── explanation_check_rater_B.csv
```

# 6. Additions Beyond the Original Replication

## 6.1. Corrected Return Expressions in the Evaluator

In every model's `06_make_fix_rate.py`, the `RETURN_EXPRESSIONS` entries for
bugs 9, 14, 16 and 17 are valid Python expressions returning the value each
Bugs4Q test checks (for example `sim_result.get_statevector(0)` instead of
`sim_result_get_statevector`). All `fix_rate.csv` files in the model
directories were generated with these corrected expressions.

## 6.2. Ablation: Corrected QGR Mutation Operator

`ablation-qgr-fix/` contains an ablation in which qmutpy's quantum gate
replacement (QGR) operator only swaps gates with the same number of qubits and
parameters. The QGR mutants, mutation reports, prompts C and D, and gpt-oss-120b
repairs were regenerated for the 9 affected bugs. The original results above are
unchanged. See [`ablation-qgr-fix/README.md`](ablation-qgr-fix/README.md) for
the patch, results, and reproduction steps.

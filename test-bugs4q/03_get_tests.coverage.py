import os
import csv
import re
import subprocess
import sys
from datetime import datetime
import importlib.util
import argparse

# -------------------------------------------------------------------------
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
COVERAGERC_PATH = os.path.join(SCRIPT_DIR, '.coveragerc')
JSON_TO_CSV_SCRIPT = os.path.join(SCRIPT_DIR, 'utils', 'json2csv.py')
BUGS4Q_ROOT_PATH = '/src/bugs4q'
BUGS4Q_SUBJECTS_FILE_PATH = os.path.join(SCRIPT_DIR, 'extracted_results.csv')
COVERAGE_DIR = os.path.join(SCRIPT_DIR, 'tests-coverage-data')
TEST_COVERAGE_CSV = os.path.join(SCRIPT_DIR, 'tests-coverage.csv')
# -------------------------------------------------------------------------
# Helper functions


def die(message):
    print(message, file=sys.stderr)
    sys.exit(1)


def run_coverage(bugs4q_root_path, bug_id, buggy_program_name, test_suite_name, json_cov_file, csv_cov_file, run_log_file, coverage_out_file, skip_mode=False):
    print(
        f"bugs4q_root_path: {bugs4q_root_path}, buggy_program_name: {buggy_program_name}, test_suite_name: {test_suite_name}")
    if not os.path.exists(JSON_TO_CSV_SCRIPT):
        die(f"[ERROR] {JSON_TO_CSV_SCRIPT} does not exist!")
    if skip_mode and all([os.path.exists(file) for file in [json_cov_file, csv_cov_file, run_log_file]]):
        print(
            f"Skipping coverage run for {bug_id} as all files are already present.\n")
        with open(run_log_file, 'r') as log:
            log_content = log.read()
            match = re.search(r"Ran (\d+) test[s]?", log_content)
            if not match:
                die("[ERROR] Failed to collect number of tests executed")
            number_of_tests = match.group(1)
        number_of_tests_skipped = 0
        match = re.search(r"OK \(skipped=(\d+)\)", log_content)
        if match:
            number_of_tests_skipped = match.group(1)
        return number_of_tests, number_of_tests_skipped

    for file in [json_cov_file, csv_cov_file, run_log_file, ".coverage"]:
        if os.path.exists(file):
            os.remove(file)
    try:
        with open(run_log_file, 'w') as log:
            cmd_str = ['coverage', 'run', '--rcfile', COVERAGERC_PATH, '--data-file',
                       coverage_out_file, '--source', buggy_program_name, '-m', 'unittest', test_suite_name]
            print(f"cmd_str: {' '.join(cmd_str)}")
            result = subprocess.run(cmd_str, cwd=os.path.join(
                BUGS4Q_ROOT_PATH, bug_id), stdout=log, stderr=log)

            if result.returncode != 0:
                print(
                    f"[WARNING] Tests failed for bug_id {bug_id}, but continuing to collect coverage data.")

        if not os.path.exists(coverage_out_file) or os.path.getsize(coverage_out_file) == 0:
            die(f"[ERROR] {coverage_out_file} does not exist or it is empty!")

        with open(run_log_file, 'r') as log:
            log_content = log.read()
            match = re.search(r"Ran (\d+) test[s]?", log_content)
            if not match:
                die("[ERROR] Failed to collect number of tests executed!")
            number_of_tests = match.group(1)

        number_of_tests_skipped = 0
        match = re.search(r"OK \(skipped=(\d+)\)", log_content)
        if match:
            number_of_tests_skipped = match.group(1)

        cmd_str = ['coverage', 'report', '--rcfile', COVERAGERC_PATH,
                   '--data-file', coverage_out_file, '-m', buggy_program_name + '.py']
        print(f"cmd_str: {' '.join(cmd_str)}")
        subprocess.run(cmd_str, check=True, stderr=subprocess.STDOUT,
                       cwd=os.path.join(BUGS4Q_ROOT_PATH, bug_id))

        cmd_str = ['coverage', 'json', '--rcfile', COVERAGERC_PATH, '--data-file', coverage_out_file,
                   '-o', json_cov_file, '--pretty-print', '--include', buggy_program_name + '.py']
        print(f"cmd_str: {' '.join(cmd_str)}")
        subprocess.run(cmd_str, check=True)

        if not os.path.exists(json_cov_file) or os.path.getsize(json_cov_file) == 0:
            die(f"[ERROR] {json_cov_file} does not exist or it is empty!")

        cmd_str = ['python', JSON_TO_CSV_SCRIPT, json_cov_file, csv_cov_file]
        print(f"cmd_str: {' '.join(cmd_str)}")
        subprocess.run(cmd_str, check=True)

        return number_of_tests, number_of_tests_skipped

    except subprocess.CalledProcessError as e:
        die(f"[ERROR] Coverage run failed for bug_id {bug_id}: {e}")
# -------------------------------------------------------------------------
# Main


parser = argparse.ArgumentParser(
    description='Run tests and collect coverage data for Bugs4Q programs.')
parser.add_argument('--skip', action='store_true',
                    help='Skip running tests and collecting coverage data if all files are already present.')
args = parser.parse_args()
skip_mode = args.skip

print(f"PID: {os.getpid()}")
print(f"Job started at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print(f"Running on: {os.uname().nodename}")

if not os.path.isdir(BUGS4Q_ROOT_PATH):
    die(f"[ERROR] {BUGS4Q_ROOT_PATH} does not exist!")

if not os.path.isfile(BUGS4Q_SUBJECTS_FILE_PATH) or os.path.getsize(BUGS4Q_SUBJECTS_FILE_PATH) == 0:
    die(f"[ERROR] {BUGS4Q_SUBJECTS_FILE_PATH} does not exist or it is empty!")

if not os.path.exists(COVERAGE_DIR):
    os.makedirs(COVERAGE_DIR)

# if os.path.exists(TEST_COVERAGE_CSV):
#     os.remove(TEST_COVERAGE_CSV)

with open(BUGS4Q_SUBJECTS_FILE_PATH, newline='') as csvfile:
    reader = csv.reader(csvfile)
    next(reader)
    for row in reader:
        bug_id = row[0]
        buggy_program_name = f'buggy_{bug_id}'
        test_suite_name = f'test_b{bug_id}'
        json_cov_file = os.path.join(COVERAGE_DIR, f"{bug_id}.json")
        csv_cov_file = os.path.join(COVERAGE_DIR, f"{bug_id}.csv")
        log_file = os.path.join(COVERAGE_DIR, f"{bug_id}-run.log")
        coverage_out_file = os.path.join(COVERAGE_DIR, f'.coverage.{bug_id}')

        print(f"bug_id: {bug_id}")
        print(f"json_cov_file: {json_cov_file}")
        print(f"csv_cov_file: {csv_cov_file}")
        print(f"log_file: {log_file}")

        number_of_tests, number_of_tests_skipped = run_coverage(
            BUGS4Q_ROOT_PATH,
            bug_id,
            buggy_program_name,
            test_suite_name,
            json_cov_file,
            csv_cov_file,
            log_file,
            coverage_out_file,
            skip_mode
        )

        if not os.path.exists(TEST_COVERAGE_CSV):
            with open(TEST_COVERAGE_CSV, 'w', newline='') as csv_output:
                writer = csv.writer(csv_output)
                writer.writerow(['bug_id', 'number_of_tests', 'number_of_tests_skipped',
                                'file', 'statement', 'line', 'covered', 'excluded'])

        with open(csv_cov_file, newline='') as covfile:
            cov_reader = csv.reader(covfile)
            next(cov_reader)
            with open(TEST_COVERAGE_CSV, 'a', newline='') as csv_output:
                writer = csv.writer(csv_output)
                for cov_row in cov_reader:
                    writer.writerow(
                        [f"Bugs4Q-id{bug_id}", number_of_tests, number_of_tests_skipped] + cov_row)

print(f"Job finished at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("DONE!")

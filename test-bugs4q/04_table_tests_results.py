import os
import csv
import json
import re
import sys
from datetime import datetime
import pandas as pd

# -------------------------------------------------------------------------
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
COVERAGERC_PATH = os.path.join(SCRIPT_DIR, '.coveragerc')
JSON_TO_CSV_SCRIPT = os.path.join(SCRIPT_DIR, 'utils', 'json2csv.py')
BUGS4Q_ROOT_PATH = '/src/bugs4q'
BUGS4Q_SUBJECTS_FILE_PATH = os.path.join(SCRIPT_DIR, 'extracted_results.csv')
COVERAGE_DIR = os.path.join(SCRIPT_DIR, 'tests-coverage-data')
TEST_COVERAGE_CSV = os.path.join(SCRIPT_DIR, 'tests-coverage.csv')
TABLE_PATH = os.path.join(SCRIPT_DIR, 'table-subjects.csv')
# -------------------------------------------------------------------------


# Helper functions
def die(message):
    print(message, file=sys.stderr)
    sys.exit(1)


# -------------------------------------------------------------------------
# Main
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

        if not os.path.exists(json_cov_file) or not os.path.exists(csv_cov_file) or not os.path.exists(log_file):
            die(f"[ERROR] {json_cov_file} or {csv_cov_file} or {log_file} does not exist!")

        print(f"bug_id: {bug_id}")
        print(f"json_cov_file: {json_cov_file}")
        print(f"csv_cov_file: {csv_cov_file}")
        print(f"log_file: {log_file}")

        # LOC
        # ==================
        loc = len(pd.read_csv(csv_cov_file)) - 1

        # #Tests, Time
        # ==================
        with open(log_file, 'r') as log:
            log_content = log.read()
        match_num_test = re.search(r"Ran (\d+) test[s]?", log_content)
        if not match_num_test:
            die("[ERROR] Failed to collect number of tests executed")
        number_of_tests = match_num_test.group(1)
        number_of_tests_skipped = 0
        match_num_skipped_test = re.search(
            r"OK \(skipped=(\d+)\)", log_content)
        if match_num_skipped_test:
            number_of_tests_skipped = match_num_skipped_test.group(1)
        number_of_tests_executed = int(
            number_of_tests) - int(number_of_tests_skipped)
        match_time = re.search(r"test[s]? in (\d+\.\d+)s", log_content)
        if not match_time:
            die("[ERROR] Failed to collect execution time")
        execution_time = match_time.group(1)

        # %Coverage
        # ==================
        with open(json_cov_file) as json_file_input:
            cov_json = json.load(json_file_input)
            covarage = cov_json['totals']['percent_covered']

        print(
            f"loc: {loc}, #Tests: {number_of_tests}, Time: {execution_time}, %Coverage: {covarage}\n")

        if not os.path.exists(TABLE_PATH):
            with open(TABLE_PATH, 'w', newline='') as csvfile:
                writer = csv.writer(csvfile)
                writer.writerow(['Algorithm', 'LOC', '#Tests',
                                'Time (seconds)', '%Coverage'])
                print(f'Header written to {TABLE_PATH}')

        with open(TABLE_PATH, 'a', newline='') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(
                [f"Bugs4Q-id{bug_id}", loc, number_of_tests_executed, execution_time, covarage])
        print(f'Data written to {TABLE_PATH}')

    df = pd.read_csv(TABLE_PATH)

    average_row = {
        'Algorithm': 'Average',
        'LOC': df['LOC'].mean(),
        '#Tests': df['#Tests'].mean(),
        'Time (seconds)': df['Time (seconds)'].astype(float).mean(),
        '%Coverage': df['%Coverage'].astype(float).mean()
    }

    with open(TABLE_PATH, 'a', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(average_row.values())

    print(f'Average row added to {TABLE_PATH}')

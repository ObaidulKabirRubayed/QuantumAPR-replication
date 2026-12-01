import os
import subprocess
import csv
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--original', action='store_true')
args = parser.parse_args()
is_original = args.original

BUGS4Q_DIR = '/src/bugs4q/' if not is_original else '/src/original-bugs4q/'
CURRENT_DIR = os.path.dirname(__file__)
OUTPUT_FILE = os.path.join(CURRENT_DIR, 'execution_results.csv') if not is_original else os.path.join(
    CURRENT_DIR, 'original_execution_results.csv')

results = []

for id in range(1, 43):
    buggy_path = os.path.join(BUGS4Q_DIR, str(id), f'buggy_{id}.py')
    fixed_path = os.path.join(BUGS4Q_DIR, str(id), f'fixed_{id}.py')

    test_buggy_path = os.path.join(BUGS4Q_DIR, str(id), f'test_b{id}.py')
    test_fixed_path = os.path.join(BUGS4Q_DIR, str(id), f'test_f{id}.py')

    result = {'id': id, 'buggy': '', 'fixed': '',
              'test_buggy': '', 'test_fixed': ''}

    try:
        subprocess.run(['python', buggy_path], check=True)
        result['buggy'] = 'Success'
    except subprocess.CalledProcessError:
        result['buggy'] = 'Error'

    try:
        subprocess.run(['python', fixed_path], check=True)
        result['fixed'] = 'Success'
    except subprocess.CalledProcessError:
        result['fixed'] = 'Error'

    if os.path.exists(test_buggy_path):
        try:
            subprocess.run(['python', test_buggy_path], check=True)
            result['test_buggy'] = 'Success'
        except subprocess.CalledProcessError:
            result['test_buggy'] = 'Error'
    else:
        result['test_buggy'] = 'Not Found'

    if os.path.exists(test_fixed_path):
        try:
            subprocess.run(['python', test_fixed_path], check=True)
            result['test_fixed'] = 'Success'
        except subprocess.CalledProcessError:
            result['test_fixed'] = 'Error'
    else:
        result['test_fixed'] = 'Not Found'

    results.append(result)

rm_list = ['out.png', 'result.txt']
for file in os.listdir(CURRENT_DIR):
    if file in rm_list:
        os.remove(os.path.join(CURRENT_DIR, file))

with open(OUTPUT_FILE, mode='w', newline='') as file:
    writer = csv.DictWriter(
        file, fieldnames=['id', 'buggy', 'fixed', 'test_buggy', 'test_fixed'])
    writer.writeheader()
    writer.writerows(results)

print(f"Execution Reuslts are saved at {OUTPUT_FILE}.")

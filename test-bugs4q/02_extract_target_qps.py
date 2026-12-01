import os
import pandas as pd
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--original', action='store_true')
args = parser.parse_args()
is_original = args.original

CURRENT_DIR = os.path.dirname(__file__)
EXE_RES_FILE = os.path.join(CURRENT_DIR, 'execution_results.csv') if not is_original else os.path.join(
    CURRENT_DIR, 'original_execution_results.csv')
OUTPUT_FILE = os.path.join(CURRENT_DIR, 'extracted_results.csv') if not is_original else os.path.join(
    CURRENT_DIR, 'original_extracted_results.csv')


df = pd.read_csv(EXE_RES_FILE)

# Condition 1: Buggy QP throws an error (tests not required) → Throw exception type bug.
condition1 = (df['buggy'] == 'Error') & (df['fixed'] == 'Success') & (
    df['test_buggy'] != 'Not Found') & (df['test_fixed'] != 'Not Found')

# Condition 2: Buggy QP runs successfully but fails the test → Output wrong type bug.
condition2 = (df['buggy'] == 'Success') & (df['fixed'] == 'Success') & (
    df['test_buggy'] == 'Error') & (df['test_fixed'] == 'Success')

combined_condition = df[condition1 | condition2]

print("Condition 1: buggy is Error and fixed is Success")
print(f"sum(condition1)={sum(condition1)}")

print("\nCondition 2: buggy and fixed are Success, test_buggyis Error, test_fixed is Success.")
print(f"sum(condition2)={sum(condition2)}")

print("\nCombined Condition: Condition 1 or Condition 2")
print(f"len(combined_condition)={len(combined_condition)}")

combined_condition.to_csv(OUTPUT_FILE, index=False)

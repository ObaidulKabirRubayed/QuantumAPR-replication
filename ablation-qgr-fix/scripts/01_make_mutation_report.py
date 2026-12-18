import pandas as pd
import os
import re
import yaml
import shutil

try:
    script_path = os.path.abspath(__file__)
except NameError:
    script_path = os.path.abspath(os.getcwd())

ablation_dir = os.path.dirname(os.path.dirname(script_path))

CSV_FILE_NAME = os.path.join(
    ablation_dir, 'mutate-bugs4q', 'bugs4q-all-mutation-operators.csv')
BASE_REPORT_DIR_ABSOLUTE = os.path.join(
    ablation_dir, 'apr-bugs4q', 'mutation_report')

ABLATION_BUG_IDS = ['1', '7', '13', '16', '17', '36', '38', '40', '42']


def extract_bug_id(target):
    match = re.search(r'buggy_(\d+)\.py', str(target))
    if match:
        return match.group(1)
    return None


def process_mutation_reports(csv_file, base_dir_path):
    csv_file_path = csv_file

    try:
        df = pd.read_csv(csv_file_path)
    except FileNotFoundError:
        print(f"Error: File '{csv_file_path}' is Not Found.")
        return
    except pd.errors.EmptyDataError:
        print(f"Error: File '{csv_file_path}' is Empty.")
        return
    except Exception as e:
        print(f"Error while reading CSV: {e}")
        return

    df['bug_id'] = df['target'].apply(extract_bug_id)
    df = df.dropna(subset=['bug_id'])
    # Reports for other bugs are not part of the ablation and stay in apr-bugs4q/.
    df = df[df['bug_id'].isin(ABLATION_BUG_IDS)]

    df['exception_traceback'] = df['exception_traceback'].fillna('')

    if os.path.exists(base_dir_path):
        shutil.rmtree(base_dir_path)
    os.makedirs(base_dir_path)

    grouped = df.groupby('bug_id')
    generated_files_count = 0

    print(f"'Report generation to {base_dir_path}' is starting...")

    for bug_id, group in grouped:
        report_dir = os.path.join(base_dir_path, str(bug_id))
        os.makedirs(report_dir, exist_ok=True)

        yaml_file_path = os.path.join(report_dir, 'report.yaml')

        report_data_list = []

        for _, row in group.iterrows():

            try:
                line_number_val = int(row['line_number'])
            except (ValueError, TypeError):
                line_number_val = None

            report_entry = {
                'mutations': [
                    {'line_number': line_number_val},
                    {'mutation_operator': row['operator']}
                ],
                'exception_traceback': row['exception_traceback'],
                'status': row['status'],
            }
            report_data_list.append(report_entry)

        try:
            with open(yaml_file_path, 'w', encoding='utf-8') as f:
                yaml.dump(report_data_list, f, default_flow_style=False,
                          allow_unicode=True, sort_keys=False)
            generated_files_count += 1
        except Exception as e:
            print(f"Error: Fail to write bug_id {bug_id}'s YAML: {e}")


if __name__ == "__main__":
    process_mutation_reports(CSV_FILE_NAME, BASE_REPORT_DIR_ABSOLUTE)

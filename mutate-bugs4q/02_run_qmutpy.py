import os
import sys
import subprocess
import argparse
import datetime
from bs4 import BeautifulSoup


# -----------------------------------------------------------------------------
# Utility function to handle errors and exit
# -----------------------------------------------------------------------------
def die(message):
    print(message, file=sys.stderr)
    sys.exit(1)

# -----------------------------------------------------------------------------
# Main function to run QMutPy on a quantum algorithm
# -----------------------------------------------------------------------------


def run_qmutpy(args):
    quantum_framework_root_path = args.quantum_framework_root_path
    bug_id = args.bug_id
    mutation_operator = args.mutation_operator
    yaml_report_output_file = args.yaml_report_output_file
    csv_report_output_file = args.csv_report_output_file
    report_html_dir = os.path.dirname(yaml_report_output_file)

    # Check if the required directories and files exist
    if not os.path.isdir(quantum_framework_root_path):
        die(f"[ERROR] {quantum_framework_root_path} does not exist!")

    yaml_to_csv_script = os.path.join(
        os.path.dirname(__file__), "utils/yaml2csv.py")
    if not os.path.isfile(yaml_to_csv_script):
        die(f"[ERROR] {yaml_to_csv_script} does not exist!")

    print(f"PID: {os.getpid()}")
    print(
        f"Job started at {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Running on: {os.uname().nodename}")

    buggy_program_name = f"buggy_{bug_id}.py"
    test_suite_name = f"test_b{bug_id}.py"
    bug_id_dir = os.path.join(quantum_framework_root_path, bug_id)

    try:
        # Run mutation testing
        mutpy_cmd = [
            "/src/qmutpy/bin/mut.py", "--target", buggy_program_name, "--unit-test", test_suite_name,
            "-m", "--operator", mutation_operator, "--report", yaml_report_output_file, "--report-html", report_html_dir,
            "--timeout-factor", "10"
        ]
        result = subprocess.run(mutpy_cmd, check=True, cwd=bug_id_dir)
        if not os.path.isfile(yaml_report_output_file) or os.path.getsize(yaml_report_output_file) == 0:
            die(f"[ERROR] {yaml_report_output_file} does not exist or it is empty!")

        # Convert YAML report to CSV
        yaml_to_csv_cmd = ["python", yaml_to_csv_script,
                           yaml_report_output_file, csv_report_output_file]
        result = subprocess.run(yaml_to_csv_cmd, check=True)
        if not os.path.isfile(csv_report_output_file) or os.path.getsize(csv_report_output_file) == 0:
            die(f"[ERROR] {csv_report_output_file} does not exist or it is empty!")

        html_files = []
        mutant_html_dir = os.path.join(report_html_dir, "mutants")
        mutant_py_dir = os.path.join(report_html_dir, "mutants_py")
        if not os.path.exists(mutant_py_dir):
            os.makedirs(mutant_py_dir)
        for file in os.listdir(mutant_html_dir):
            if file.endswith(".html"):
                html_files.append(file)

        for html_file in html_files:
            py_file = f"{mutation_operator}_{html_file.rstrip('.html')}.py"
            html_file_path = os.path.join(mutant_html_dir, html_file)
            with open(html_file_path, 'r', encoding='utf-8') as file:
                html_data = file.read()

                soup = BeautifulSoup(html_data, 'html.parser')

                # mutated_code_content = soup.find('pre').get_text()
                mutated_code_content = soup.find_all(
                    'pre', class_=lambda x: x and 'python' in x)
                assert len(mutated_code_content) == 1
                mutated_code_content = mutated_code_content[0].get_text()

                py_file_path = os.path.join(mutant_py_dir, py_file)
                with open(py_file_path, 'w', encoding='utf-8') as py_file:
                    py_file.write(mutated_code_content)

    except subprocess.CalledProcessError as e:
        die(f"[ERROR] {e}")

    print(
        f"Job finished at {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("DONE!")

# -----------------------------------------------------------------------------
# Argument parsing
# -----------------------------------------------------------------------------


def parse_args():
    parser = argparse.ArgumentParser(
        description="Run QMutPy on a single quantum algorithm.")
    parser.add_argument('--quantum_framework_root_path',
                        required=True, help='Root path of the quantum framework')
    parser.add_argument('--bug_id', required=True, help='ID of the bugs4q')
    parser.add_argument('--mutation_operator', required=True,
                        help='Name of the mutation operator')
    parser.add_argument('--yaml_report_output_file', required=True,
                        help='Path to the output YAML report file')
    parser.add_argument('--csv_report_output_file', required=True,
                        help='Path to the output CSV report file')
    return parser.parse_args()


# -----------------------------------------------------------------------------
# Main execution
# -----------------------------------------------------------------------------
if __name__ == '__main__':
    args = parse_args()
    run_qmutpy(args)

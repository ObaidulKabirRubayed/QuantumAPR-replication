import os
import sys
import csv
import argparse

# -----------------------------------------------------------------------------
# Utility function to handle errors and exit
# -----------------------------------------------------------------------------


def die(message):
    print(message, file=sys.stderr)
    sys.exit(1)

# -----------------------------------------------------------------------------
# Function to check if a path exists
# -----------------------------------------------------------------------------


def check_path(path, is_file=False, is_dir=False, allow_empty=False):
    if is_file and not os.path.isfile(path):
        die(f"[ERROR] {path} does not exist or is not a file!")
    if is_dir and not os.path.isdir(path):
        die(f"[ERROR] {path} does not exist or is not a directory!")
    if is_file and not allow_empty and os.path.getsize(path) == 0:
        die(f"[ERROR] {path} is empty!")

# -----------------------------------------------------------------------------
# Main function to create the jobs file
# -----------------------------------------------------------------------------


def create_qmutpy_jobs(args):
    quantum_framework_name = args.quantum_framework_name
    quantum_framework_root_path = args.quantum_framework_root_path
    quantum_subjects_file_path = args.quantum_subjects_file_path
    quantum_mutation_operators_file_path = args.quantum_mutation_operators_file_path
    report_output_dir = args.report_output_dir
    jobs_file_path = args.jobs_file_path

    # Check whether the required paths exist
    check_path(quantum_framework_root_path, is_dir=True)
    check_path(quantum_subjects_file_path, is_file=True)
    check_path(quantum_mutation_operators_file_path, is_file=True)

    # Create the output directory if it doesn't exist
    os.makedirs(report_output_dir, exist_ok=True)

    # Create or overwrite the jobs file
    try:
        with open(jobs_file_path, 'w') as jobs_file:
            # Read mutation operators from CSV
            with open(quantum_mutation_operators_file_path, 'r') as mut_op_file:
                mut_op_reader = csv.reader(mut_op_file)
                next(mut_op_reader)  # Skip header
                for mutation_operator_row in mut_op_reader:
                    mutation_operator_id = mutation_operator_row[1]

                    # Read subjects from CSV
                    with open(quantum_subjects_file_path, 'r') as subject_file:
                        subject_reader = csv.reader(subject_file)
                        next(subject_reader)  # Skip header
                        for subject_row in subject_reader:
                            bug_id = subject_row[0]

                            exp_dir = os.path.join(
                                report_output_dir, quantum_framework_name, bug_id, mutation_operator_id)
                            os.makedirs(exp_dir, exist_ok=True)

                            yaml_report_file = os.path.join(
                                exp_dir, "data.yaml")
                            csv_report_file = os.path.join(exp_dir, "data.csv")
                            log_file = os.path.join(exp_dir, "log.txt")

                            # Write to the jobs file
                            jobs_file.write(
                                f"python {os.path.join(SCRIPT_DIR, '02_run_qmutpy.py')} "
                                f"--quantum_framework_root_path \"{quantum_framework_root_path}\" "
                                f"--bug_id \"{bug_id}\" "
                                f"--mutation_operator \"{mutation_operator_id}\" "
                                f"--yaml_report_output_file \"{yaml_report_file}\" "
                                f"--csv_report_output_file \"{csv_report_file}\" >> \"{log_file}\" 2>&1\n"
                            )
    except Exception as e:
        die(f"[ERROR] Failed to create jobs file: {e}")

    print("All jobs have been created! To now run jobs in parallel execute the following command:")
    print(
        f"nohup parallel --progress -j $(nproc) -a /src/mutate-bugs4q/qiskit-aqua-jobs.txt > /src/mutate-bugs4q/qiskit-aqua-jobs.txt-gnu-parallel-jobs.txt.log 2>&1 &")
    print("DONE!")

# -----------------------------------------------------------------------------
# Argument parsing
# -----------------------------------------------------------------------------


def parse_args():
    DEFAULT_ARGS = {
        'quantum_framework_name': 'bugs4q',
        'quantum_framework_root_path': '/src/bugs4q',
        'quantum_subjects_file_path': '/src/test-bugs4q/extracted_results_for_limited_mutation.csv',
        # 'quantum_subjects_file_path': '/src/test-bugs4q/test_extracted_results.csv',
        'quantum_mutation_operators_file_path': '/src/mutate-bugs4q/mutation-operators.csv',
        'report_output_dir': '/src/mutate-bugs4q',
        'jobs_file_path': '/src/mutate-bugs4q/qiskit-aqua-jobs.txt',
    }
    parser = argparse.ArgumentParser(
        description="Create a jobs file for QMutPy based mutation testing.")
    parser.add_argument('--quantum_framework_name', help='Name of the quantum framework (e.g., qiskit-aqua)',
                        default=DEFAULT_ARGS['quantum_framework_name'])
    parser.add_argument('--quantum_framework_root_path', help='Root path of the quantum framework',
                        default=DEFAULT_ARGS['quantum_framework_root_path'])
    parser.add_argument('--quantum_subjects_file_path', help='Path to the CSV file with quantum subjects',
                        default=DEFAULT_ARGS['quantum_subjects_file_path'])
    parser.add_argument('--quantum_mutation_operators_file_path', help='Path to the CSV file with mutation operators',
                        default=DEFAULT_ARGS['quantum_mutation_operators_file_path'])
    parser.add_argument('--report_output_dir', help='Directory to output the mutation testing reports',
                        default=DEFAULT_ARGS['report_output_dir'])
    parser.add_argument('--jobs_file_path', help='Path to the jobs file that will be created',
                        default=DEFAULT_ARGS['jobs_file_path'])
    return parser.parse_args()


# -----------------------------------------------------------------------------
# Main execution
# -----------------------------------------------------------------------------
if __name__ == '__main__':
    # Get the script directory (equivalent to SCRIPT_DIR in bash)
    SCRIPT_DIR = os.path.dirname(os.path.realpath(__file__))
    # Parse command-line arguments
    args = parse_args()

    # Create the jobs file
    create_qmutpy_jobs(args)

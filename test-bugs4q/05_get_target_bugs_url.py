import csv
import os


def main():
    input_file = '/src/test-bugs4q/original_extracted_results.csv'
    output_file = '/src/test-bugs4q/target_bugs_url.csv'
    bugs4q_dir = '/src/original-bugs4q'

    results = []

    with open(input_file, 'r', newline='') as file:
        reader = csv.DictReader(file)
        for row in reader:
            bug_id = row['id']

            info_file = os.path.join(bugs4q_dir, bug_id, f'info_{bug_id}.csv')

            if os.path.exists(info_file):
                with open(info_file, 'r', newline='') as info_file_handle:
                    info_reader = csv.DictReader(
                        info_file_handle, delimiter=';')
                    for info_row in info_reader:
                        results.append({
                            'bug_id': info_row['BugID'],
                            'url': info_row['Url'],
                            'bug_type': info_row['Bug-Type']
                        })
                        break
            else:
                print(f"Warning: info_{bug_id}.csv not found")

    with open(output_file, 'w', newline='') as file:
        fieldnames = ['bug_id', 'url', 'bug_type']
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    print(f"Target bugs URL information saved to {output_file}")
    print(f"Total bugs processed: {len(results)}")


if __name__ == "__main__":
    main()

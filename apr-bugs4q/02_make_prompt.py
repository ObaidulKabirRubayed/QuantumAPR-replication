import re
from pathlib import Path

cur_dir = Path(__file__).resolve().parent

TEMPLATE_VERSION = "0.0.2"
TEMPLATE_DIR = cur_dir.joinpath(f"prompt_template/{TEMPLATE_VERSION}")

INPUT_FILE_NAME = "prompt_content.txt"


def extract_section(text: str, section_name: str) -> str:
    pattern = rf"# {re.escape(section_name)}(.*?)(?=\n# |\Z)"
    match = re.search(pattern, text, re.DOTALL)
    if not match:
        return ""

    section_text = match.group(1)

    first_idx = section_text.find("```")
    last_idx = section_text.rfind("```")

    if first_idx == -1 or last_idx == -1 or first_idx == last_idx:
        return ""

    return section_text[first_idx + 3:last_idx].strip()


def main():
    # bug_id_list = [1, 5, 7, 9, 11, 13, 16, 17, 28, 35, 36, 38, 40, 42]
    bug_id_list = [1, 5, 7, 8, 9, 10, 11, 13, 14, 16, 17, 28, 31, 35, 36, 38, 40, 42]
    prompt_type_list = ["a", "b", "c", "d"]

    for bug_id in bug_id_list:
        print(f"BUG ID = {bug_id}")
        for prompt_type in prompt_type_list:
            INPUT_FILE = cur_dir.joinpath(
                f"fix-bugs4q/{bug_id}/prompt/{INPUT_FILE_NAME}")
            OUTPUT_DIR = cur_dir.joinpath(
                f"fix-bugs4q/{bug_id}/prompt/{TEMPLATE_VERSION}")
            OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
            OUTPUT_FILE = OUTPUT_DIR.joinpath(
                f"prompt_{prompt_type}.txt")

            TEMPLATE_FILE = f"{TEMPLATE_DIR}/prompt_{prompt_type}.txt"
            template_text = Path(TEMPLATE_FILE).read_text(encoding="utf-8")
            input_text = Path(INPUT_FILE).read_text(encoding="utf-8")

            buggy_code = extract_section(input_text, "Buggy Code")
            bug_desc = extract_section(input_text, "Bug Description")
            expected_behavior = extract_section(
                input_text, "Expected Behavior")
            current_result = extract_section(input_text, "Current Result")
            mutation_analysis_result = extract_section(
                input_text, "Mutation Analysis Result")

            if not buggy_code:
                print("⚠️ Buggy Code section is not found.")
            if not bug_desc:
                print("⚠️ Bug Description section is not found.")
            if not expected_behavior:
                print("⚠️ Expected Behavior section is not found.")
            if not current_result:
                print("⚠️ Current Result section is not found.")
            if not mutation_analysis_result:
                print("⚠️ Mutation Analysis Result section is not found.")

            filled = (
                template_text
                .replace("[Buggy Code]", buggy_code)
                .replace("[Bug Description]", bug_desc)
                .replace("[Expected Behavior]", expected_behavior)
                .replace("[Current Result]", current_result)
                .replace("[Mutation Analysis Result]", mutation_analysis_result)
            )

            Path(OUTPUT_FILE).write_text(filled, encoding="utf-8")
            print(f"✅ The results is saved in {OUTPUT_FILE}.")
        print()


if __name__ == "__main__":
    main()

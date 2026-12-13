import json
from pathlib import Path
import re
import sys

args = sys.argv
ITR_NUM = args[1]


TEMPLATE_VER = "0.0.2"

bug_id_list = [1, 5, 7, 8, 9, 10, 11, 13, 14, 16, 17, 28, 31, 35, 36, 38, 40, 42]
prompt_type_list = ["a", "b", "c", "d"]

for bug_id in bug_id_list:
    for prompt_type in prompt_type_list:
        # cur_dir = Path(__file__).resolve().parent
        cur_dir = Path(__file__).resolve().parent.parent / "gpt-oss-120b-results"
        log_file_path = cur_dir.joinpath(
            f"fix-bugs4q/{bug_id}/gpt-5/{prompt_type}/log/log_{TEMPLATE_VER}_{ITR_NUM}.txt")

        output_file_dir = cur_dir.joinpath(
            f"fix-bugs4q/{bug_id}/gpt-5/{prompt_type}/result")
        output_file_dir.mkdir(parents=True, exist_ok=True)
        output_file_path = output_file_dir.joinpath(
            f"result_{TEMPLATE_VER}_{ITR_NUM}.txt")

        fixed_code_file_dir = cur_dir.joinpath(
            f"fix-bugs4q/{bug_id}/gpt-5/{prompt_type}/fixed_code")
        fixed_code_file_dir.mkdir(parents=True, exist_ok=True)
        fixed_code_file_path = fixed_code_file_dir.joinpath(
            f"fixed_code_{TEMPLATE_VER}_{ITR_NUM}.py")

        fix_description_file_dir = cur_dir.joinpath(
            f"fix-bugs4q/{bug_id}/gpt-5/{prompt_type}/fix_description")
        fix_description_file_dir.mkdir(parents=True, exist_ok=True)
        fix_description_file_path = fix_description_file_dir.joinpath(
            f"fixed_description_{TEMPLATE_VER}_{ITR_NUM}.txt")

        with open(log_file_path, "r", encoding="utf-8") as f:
            response = json.load(f)

        answer_text = response["output"][1]["content"][0]["text"]
        answer_text_file_path = cur_dir.joinpath(
            f"all-answer-text/answer-text_bug-id_{bug_id}_pattern_{prompt_type}_run_{ITR_NUM}.txt")
        answer_text_file_path.parent.mkdir(parents=True, exist_ok=True)
        with open(answer_text_file_path, "w", encoding="utf-8") as f:
            f.write(answer_text)

        fixed_code = ""
        fix_description = ""

        try:
            code_match = re.search(
                r"```python\n(.*?)\n```", answer_text, re.DOTALL)
            if code_match:
                fixed_code = code_match.group(1).strip()
            else:
                print(
                    f"[WARN] {prompt_type}: fixed_code (```python) was not found.")

            desc_match = re.search(
                r"fix_description:\s*(.*?)(?=\n---|$)", answer_text, re.DOTALL)
            if desc_match:
                fix_description = desc_match.group(1).strip()
            else:
                print(f"[WARN] {prompt_type}: fix_description was not found.")

            if not code_match and not desc_match:
                print(
                    f"[WARN] {prompt_type}: The format is not parseable. The raw text will be used as code.")
                fixed_code = answer_text
        except Exception as e:
            print(
                f"[ERROR] {prompt_type}: An error occurred while parsing the text: {e}")
            fixed_code = answer_text
            fix_description = ""

        with open(output_file_path, "w", encoding="utf-8") as f:
            f.write("----- fixed_code -----\n")
            if type(fixed_code) != str:
                f.write(str(fixed_code) + "\n\n")
            else:
                f.write(fixed_code + "\n\n")
            f.write("----- fix_description -----\n")
            f.write(fix_description + "\n")

        with open(fixed_code_file_path, "w", encoding="utf-8") as f:
            if type(fixed_code) != str:
                f.write(str(fixed_code) + "\n\n")
            else:
                f.write(fixed_code + "\n\n")

        with open(fix_description_file_path, "w", encoding="utf-8") as f:
            f.write(fix_description + "\n")

from pathlib import Path
import os
import json
import sys
import urllib.request

args = sys.argv
ITR_NUM = args[1]

TEMPLATE_VER = "0.0.2"

bug_id_list = [1, 5, 7, 8, 9, 10, 11, 13, 14, 16, 17, 28, 31, 35, 36, 38, 40, 42]
prompt_type_list = ["a", "b", "c", "d"]

OLLAMA_HOST = os.environ.get("OLLAMA_HOST", "http://127.0.0.1:11434")
OLLAMA_MODEL = os.environ.get("OLLAMA_MODEL", "qwen2.5-coder:7b")


def generate_local(system_prompt, user_input):
    body = json.dumps({
        "model": OLLAMA_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_input},
        ],
        "stream": False,
    }).encode()
    req = urllib.request.Request(
        f"{OLLAMA_HOST}/api/chat",
        data=body,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=3600) as resp:
        data = json.load(resp)
    return data["message"]["content"]


for bug_id in bug_id_list:
    print(f"BUG_ID={bug_id}, ITR_NUM={ITR_NUM}, TEMPLATE_VER={TEMPLATE_VER}")
    for prompt_type in prompt_type_list:
        cur_dir = Path(__file__).resolve().parent

        input_file_path = cur_dir.joinpath(
            f"fix-bugs4q/{bug_id}/prompt/{TEMPLATE_VER}/prompt_{prompt_type}.txt")

        system_prompt_file_path = cur_dir.joinpath(
            f"prompt_template/system_prompt.txt")

        output_file_dir = cur_dir.joinpath(
            f"fix-bugs4q/{bug_id}/gpt-5/{prompt_type}/log")
        output_file_dir.mkdir(parents=True, exist_ok=True)
        
        output_file_path = output_file_dir.joinpath(
            f"log_{TEMPLATE_VER}_{ITR_NUM}.txt")

        with open(input_file_path, "r", encoding="utf-8") as f:
            user_input = f.read()

        with open(system_prompt_file_path, "r", encoding="utf-8") as f:
            system_prompt = f.read()

        answer_text = generate_local(system_prompt, user_input)
        wrapped = {"output": [{}, {"content": [{"text": answer_text}]}]}
        output_file_path.write_text(
            json.dumps(wrapped, indent=2, ensure_ascii=False), encoding="utf-8"
        )

        print(answer_text)
        print(f"Response is saved in {output_file_path}.")

    print()

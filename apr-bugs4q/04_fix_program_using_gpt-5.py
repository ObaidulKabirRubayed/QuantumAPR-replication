from openai import OpenAI
from pathlib import Path
import os
import json
import sys

args = sys.argv
ITR_NUM = args[1]

client = OpenAI()


TEMPLATE_VER = "0.0.2"

bug_id_list = [1, 5, 7, 9, 11, 13, 16, 17, 28, 35, 36, 38, 40, 42]
prompt_type_list = ["a", "b", "c", "d"]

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

        response = client.responses.create(
            model="gpt-5",
            input=[
                {
                    "role": "developer",
                    "content": [
                        {
                            "type": "input_text",
                            "text": system_prompt
                        }
                    ]
                },
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "input_text",
                            "text": user_input
                        }
                    ]
                }
            ],
            text={
                "format": {
                    "type": "text"
                },
                "verbosity": "medium"
            },
            reasoning={
                "effort": "medium"
            },
            tools=[],
            store=True,
            include=[
                "reasoning.encrypted_content",
                "web_search_call.action.sources"
            ]
        )

        output_text = json.dumps(response.model_dump(),
                                 indent=2, ensure_ascii=False)

        with open(output_file_path, "w", encoding="utf-8") as f:
            f.write(output_text)

        print(response.output[1].content[0].text)
        print(f"✅ Response is saved in {output_file_path}.")

    print()

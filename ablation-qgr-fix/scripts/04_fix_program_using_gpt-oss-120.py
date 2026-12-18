from openai import OpenAI
from pathlib import Path
import os
import json
import sys
import time

args = sys.argv
ITR_NUM = args[1]

# client = OpenAI()

from azure.identity import DefaultAzureCredential, get_bearer_token_provider

endpoint = "https://foundry-faculty-instruction.services.ai.azure.com/openai/v1"
deployment_name = "gpt-oss-120b"
token_provider = get_bearer_token_provider(
    DefaultAzureCredential(),
    "https://ai.azure.com/.default",
)
client = OpenAI(base_url=endpoint, api_key=token_provider)


TEMPLATE_VER = "0.0.2"

bug_id_list = [1, 7, 13, 16, 17, 36, 38, 40, 42]
prompt_type_list = ["c", "d"]

for bug_id in bug_id_list:
    print(f"BUG_ID={bug_id}, ITR_NUM={ITR_NUM}, TEMPLATE_VER={TEMPLATE_VER}")
    for prompt_type in prompt_type_list:
        ablation_dir = Path(__file__).resolve().parent.parent
        cur_dir = ablation_dir / "apr-bugs4q"

        input_file_path = cur_dir.joinpath(
            f"fix-bugs4q/{bug_id}/prompt/{TEMPLATE_VER}/prompt_{prompt_type}.txt")

        system_prompt_file_path = ablation_dir.parent.joinpath(
            f"apr-bugs4q/prompt_template/system_prompt.txt")

        output_file_dir = ablation_dir.joinpath(
            f"gpt-oss-120b-results/fix-bugs4q/{bug_id}/gpt-5/{prompt_type}/log")
        output_file_dir.mkdir(parents=True, exist_ok=True)
        output_file_path = output_file_dir.joinpath(
            f"log_{TEMPLATE_VER}_{ITR_NUM}.txt")

        if output_file_path.exists():
            print(f"Skipping existing {output_file_path}")
            continue
        with open(input_file_path, "r", encoding="utf-8") as f:
            user_input = f.read()

        with open(system_prompt_file_path, "r", encoding="utf-8") as f:
            system_prompt = f.read()

        # response = client.responses.create(
        #     model="gpt-5",
        #     input=[
        #         {
        #             "role": "developer",
        #             "content": [
        #                 {
        #                     "type": "input_text",
        #                     "text": system_prompt
        #                 }
        #             ]
        #         },
        #         {
        #             "role": "user",
        #             "content": [
        #                 {
        #                     "type": "input_text",
        #                     "text": user_input
        #                 }
        #             ]
        #         }
        #     ],
        #     text={
        #         "format": {
        #             "type": "text"
        #         },
        #         "verbosity": "medium"
        #     },
        #     reasoning={
        #         "effort": "medium"
        #     },
        #     tools=[],
        #     store=True,
        #     include=[
        #         "reasoning.encrypted_content",
        #         "web_search_call.action.sources"
        #     ]
        # )

        for attempt in range(5):
            try:
                response = client.chat.completions.create(
                    model=deployment_name,
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_input},
                    ],
                    max_tokens=16000,
                    timeout=900,
                )
                break
            except Exception as e:
                wait = 10 * (2 ** attempt)
                print(f"[WARN] attempt {attempt+1} failed: {e}. Retrying in {wait}s...")
                time.sleep(wait)
        else:
            raise RuntimeError(f"Failed after 5 attempts: bug={bug_id}, prompt={prompt_type}")

        answer_text = response.choices[0].message.content or ""
        wrapped = {"output": [{}, {"content": [{"text": answer_text}]}]}

        with open(output_file_path, "w", encoding="utf-8") as f:
            f.write(json.dumps(wrapped, indent=2, ensure_ascii=False))

        print(answer_text)
        print(f"Response is saved in {output_file_path}.")

        # output_text = json.dumps(response.model_dump(),
        #                          indent=2, ensure_ascii=False)

        # with open(output_file_path, "w", encoding="utf-8") as f:
        #     f.write(output_text)

        # print(response.output[1].content[0].text)
        # print(f"✅ Response is saved in {output_file_path}.")

    print()

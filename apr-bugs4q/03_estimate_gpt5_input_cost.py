import sys
import tiktoken
from pathlib import Path


PRICE_PER_1K_INPUT_TOKENS = 0.00125
TEMPLATE_VERSION = "0.0.2"


def estimate_cost(file_path: str, model: str = "gpt-5"):
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()

    try:
        enc = tiktoken.encoding_for_model(model)
    except KeyError:
        enc = tiktoken.get_encoding("cl100k_base")

    tokens = enc.encode(text)
    num_tokens = len(tokens)

    cost = (num_tokens / 1000) * PRICE_PER_1K_INPUT_TOKENS

    return cost


if __name__ == "__main__":
    bug_id_list = [1, 5, 7, 9, 11, 13, 16, 17, 28, 35, 36, 38, 40, 42]
    prompt_type_list = ["a", "b", "c"]

    cur_dir = Path(__file__).resolve().parent
    total_cost = 0

    for bug_id in bug_id_list:
        for prompt_type in prompt_type_list:
            prompt_file = cur_dir.joinpath(
                f"fix-bugs4q/{bug_id}/prompt/{TEMPLATE_VERSION}/prompt_{prompt_type}.txt")
        total_cost += estimate_cost(prompt_file)

    print(f"Estimated input cost: ${total_cost:.6f} USD")

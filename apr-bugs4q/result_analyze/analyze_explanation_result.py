import pandas as pd
from pathlib import Path

cur_dir = Path(__file__).resolve().parent

result_file_path = cur_dir.joinpath("../result/explanation_check.csv")
df = pd.read_csv(result_file_path)

df.fillna(method='ffill', inplace=True)

prompt_map = {1: "S+D", 2: "S+D+M", 3: "S", 4: "S+M"}
df['prompt type'] = df['prompt type'].map(prompt_map)

cols = [
    "Correctness_Position", "Correctness_Cause", "Correctness_Change",
    "Completeness_Position", "Completeness_Cause", "Completeness_Change",
    "Complexity_Position", "Complexity_Cause", "Complexity_Change"
]

summary = df.groupby('prompt type')[cols].sum().T

summary.index = summary.index.str.split("_", expand=True)
summary.index.names = ["Category", ""]

summary.columns = pd.MultiIndex.from_product(
    [["Prompt Type"], summary.columns])


def bold_row_conditional(row):
    category = row.name[0]
    if category == "Complexity":
        min_val = row.min()
        return [f"\\textbf{{{v}}}" if v == min_val else str(v) for v in row]
    else:
        max_val = row.max()
        return [f"\\textbf{{{v}}}" if v == max_val else str(v) for v in row]


summary_bold = summary.apply(
    bold_row_conditional, axis=1, result_type='expand')
summary_bold.index = summary.index
summary_bold.columns = summary.columns

latex_table = summary_bold.to_latex(
    escape=False,
    caption="Count of TRUE values",
    label="tab:rq2-result"
)

output_file_path = cur_dir.joinpath("../result/explanation_summary.tex")
with open(output_file_path, "w") as f:
    f.write(latex_table)

print("✅ Saved the aggregated count of TRUE values in LaTeX format.:", output_file_path)

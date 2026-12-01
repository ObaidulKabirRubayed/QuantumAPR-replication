import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
import pyvenn.venn as venn

# ======== settings ========
cur_dir = Path(__file__).resolve().parent
csv_path = cur_dir.joinpath("../result/fix_rate.csv")
pdf_path = cur_dir.joinpath("../result/venn_diagram.pdf")
# ======================

df = pd.read_csv(csv_path, dtype=str)

df['bug_id'] = df['bug_id'].fillna(method='ffill')

sets = {}
for prompt in ["A", "B", "C", "D"]:
    col = df.loc[df["prompt_type"] == prompt, "fixed_at_least_once"]
    bug_ids = set(df.loc[(df["prompt_type"] == prompt)
                  & (col == "ok"), "bug_id"])
    sets[prompt] = bug_ids

labels = venn.get_labels([sets["A"], sets["B"], sets["C"], sets["D"]],
                         fill=['number'])

empty_names = ["", "", "", ""]

fig, ax = venn.venn4(labels, names=empty_names)

ax.legend().remove()


for text in ax.texts:
    text.set_fontsize(20)

    if text.get_text() != "0":
        text.set_fontweight('bold')

fig.set_size_inches(10, 6.5)
ax.set_aspect('auto')

all_patches = [circle for circle in ax.patches]

legend_names_sorted = [
    'S',       # A
    'S+D',     # B
    'S+M',     # D
    'S+D+M'    # C
]

# all_patches[0] = A, [1] = B, [2] = C, [3] = D
patches_sorted = [
    all_patches[0],  # S (A)
    all_patches[1],  # S+D (B)
    all_patches[3],  # S+M (D)
    all_patches[2]   # S+D+M (C)
]


fig.legend(
    patches_sorted,
    legend_names_sorted,
    loc='center right',
    ncol=1,
    fontsize=20,
    frameon=False,
    bbox_to_anchor=(1.1, 0.5)
)

fig.savefig(
    pdf_path,
    bbox_inches='tight',
    # pad_inches=0
)

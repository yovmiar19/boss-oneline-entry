import os

LINE = (
    "Sir, your 6:47pm Friday 'quick question?' met my resignation "
    "in the printer queue, right behind final_v7_REAL."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)

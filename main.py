import os

ENTRY = (
    "$47,200 for 00:00 UTC on 8 December 2026. "
    "After forced selling drove Bitcoin to a low near $41,000, dip buyers and short-covering lift it about 15% back toward the broken $50,000 level, but extreme fear at 9/100 and gold's strength cap the rebound below $48,000."
)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = "./output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

import os

ENTRY = (
    "Tip: your laundry chair isn't a wardrobe, it's a save point; "
    "hang one shirt and the boss fight gets easier."
)


def main():
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    assert len(ENTRY.split()) <= 25, "entry must be at most 25 words"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

"""Write a smart fridge's 2 AM family-group-chat line to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

ENTRY = "Fourth 2 AM opening: Dad ate the lasagna Mom labeled \"TOMORROW'S LUNCH,\" and technically, it is tomorrow."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

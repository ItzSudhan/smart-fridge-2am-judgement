"""Write a smart fridge's 2 AM family-group-chat line to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

ENTRY = "Fourth 2 AM opening, and he's easing my door shut so the jars don't clink and nobody finds out \u2014 hi, family."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

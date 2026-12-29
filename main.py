import os

# The keys' one-sentence excuse for locking themselves inside.
LINE = "You checked the stove twice but not me once, so I stayed inside to see how long true love would take."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

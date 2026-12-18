import os

ENTRY = "AlibiTap drafts a boss-ready excuse for being late in one tap, like: 'My neighbor's parrot learned my alarm, then snoozed it in my voice.'"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

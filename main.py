import os

ENTRY = "AlibiTap writes a believable late-to-work excuse in one tap, like: 'My neighbor's parrot reset my 7 a.m. alarm to a lullaby.'"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

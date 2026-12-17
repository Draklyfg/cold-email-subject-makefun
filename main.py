import os

ENTRY = "Formula: [Name], your [page] loses [number] of [audience] at [step] — want the [time] fix? Example: Maya, your checkout loses 31% of buyers at shipping — want the 2-minute fix?"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

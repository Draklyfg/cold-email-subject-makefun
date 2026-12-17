import os

ENTRY = "Formula: [Name], how [peer] raised [metric] [number] in [weeks] — want a 3-line summary? Example: Priya, how Loopwork raised trial-to-paid 31% in 6 weeks — want a 3-line summary?"


def main():
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

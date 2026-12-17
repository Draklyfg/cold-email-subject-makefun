import os

ENTRY = "Formula: [Name] — [peer] got [result] fixing [shared step]. Want the 2-minute breakdown? Example: Maya — Acme cut checkout drop-off 18% by moving shipping earlier. Want the 2-minute breakdown?"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

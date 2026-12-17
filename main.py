import os

ENTRY = "Formula: [Name], [trigger]: [peer]'s [result+number] in [time], no [pain] — send teardown? Example: Sam, hiring 3 SDRs: Relay's 42 meetings in 30 days, no extra headcount — send teardown?"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

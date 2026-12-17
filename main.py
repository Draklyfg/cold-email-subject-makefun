import os

ENTRY = "[Name], [specific result] for [their company] without [pain] — e.g., 'Maya, cut onboarding churn 18% at Loopwork without adding headcount'"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

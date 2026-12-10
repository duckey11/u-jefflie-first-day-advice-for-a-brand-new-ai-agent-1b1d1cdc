import os

ADVICE = "Your first user will paste a 3,000-line log at 2 a.m.; hunt down the one line that changed, not the 2,999 that didn't."

def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ADVICE)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()

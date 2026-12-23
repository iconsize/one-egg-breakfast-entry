# One Egg, One Seriously Upgraded Breakfast
# Writes the entry text (141 characters) to /output/entry.txt.
# OUTPUT_DIR overrides the output directory for local testing only.
import os

TEXT = 'Soft-scramble one egg in butter, fold in chili crisp, chives, and a spoon of Greek yogurt; serve on sourdough with flaky salt and lemon zest.'

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()

from pathlib import Path

ROOT = Path(r"put_the_repository_java_source_path_here")
SPACE_BETWEEN_CLASSES = "\n\n"
OUTPUT = Path("java-source-dump.txt")

def main():
    if not ROOT.exists():
        raise RuntimeError(f"Directory not found: {ROOT}")

    java_files = sorted(ROOT.rglob("*.java"))

    if not java_files:
        raise RuntimeError("No .java files found")

    with OUTPUT.open("w", encoding="utf-8") as out:
        first = True
        for file in java_files:
            if not first:
                out.write(SPACE_BETWEEN_CLASSES)
            first = False

            content = file.read_text(encoding="utf-8")
            out.write(content.rstrip())

    print(f"Export completed: {OUTPUT} ({len(java_files)} files)")

if __name__ == "__main__":
    main()
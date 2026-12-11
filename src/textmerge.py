import argparse
from pathlib import Path


DEFAULT_TXT_DIR = Path("./output/text")
DEFAULT_MERGED_FILE = Path("./output/merged_output.txt")


def merge_txt_files(txt_dir: Path, merged_file: Path) -> None:
    txt_files = sorted(txt_dir.glob("*.txt"))

    if not txt_files:
        print(f"No .txt files found in {txt_dir.resolve()}")
        return

    merged_file.parent.mkdir(parents=True, exist_ok=True)
    with merged_file.open("w", encoding="utf-8") as outfile:
        for txt_file in txt_files:
            # Avoid reading the merged file into itself if saved in the same folder
            if txt_file.resolve() == merged_file.resolve():
                continue

            outfile.write(f"==============================\n")
            outfile.write(f"FILE: {txt_file.name}\n")
            outfile.write(f"==============================\n\n")
            outfile.write(txt_file.read_text(encoding="utf-8").strip())
            outfile.write("\n\n\n")

    print(f"Merged {len(txt_files)} files into {merged_file.resolve()}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Merge text files into one organized output document."
    )
    parser.add_argument(
        "txt_dir",
        nargs="?",
        type=Path,
        default=DEFAULT_TXT_DIR,
        help="Folder containing .txt files (default: output/text)",
    )
    parser.add_argument(
        "--merged-file",
        type=Path,
        default=DEFAULT_MERGED_FILE,
        help="Output path (default: output/merged_output.txt)",
    )
    args = parser.parse_args()

    txt_dir = args.txt_dir.resolve()
    if not txt_dir.is_dir():
        parser.error(f"text folder does not exist: {txt_dir}")

    merge_txt_files(txt_dir, args.merged_file.resolve())


if __name__ == "__main__":
    main()

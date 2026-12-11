import argparse
from pathlib import Path
from pptx_convert import extract_text_from_pptx


def convert_and_merge(
    input_dir: Path,
    txt_dir: Path,
    merged_file: Path,
    include_notes: bool = True,
) -> None:
    pptx_files = sorted(input_dir.glob("*.pptx"))
    pptx_files = [path for path in pptx_files if not path.name.startswith("~$")]

    if not pptx_files:
        print(f"No .pptx files found in {input_dir.resolve()}")
        return

    txt_dir.mkdir(parents=True, exist_ok=True)
    converted_files = []

    for pptx_file in pptx_files:
        txt_file = txt_dir / f"{pptx_file.stem}.txt"
        text = extract_text_from_pptx(pptx_file, include_notes)
        txt_file.write_text(text, encoding="utf-8")
        converted_files.append(txt_file)
        print(f"Converted: {pptx_file.name} -> {txt_file}")

    merged_file.parent.mkdir(parents=True, exist_ok=True)
    with merged_file.open("w", encoding="utf-8") as outfile:
        for txt_file in converted_files:
            outfile.write("==============================\n")
            outfile.write(f"FILE: {txt_file.name}\n")
            outfile.write("==============================\n\n")
            outfile.write(txt_file.read_text(encoding="utf-8").strip())
            outfile.write("\n\n\n")

    print(f"Merged {len(converted_files)} files into {merged_file.resolve()}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Convert every PowerPoint in a folder to text files and merge them."
    )
    parser.add_argument(
        "input_dir",
        type=Path,
        help="Folder containing the .pptx files",
    )
    parser.add_argument(
        "--txt-dir",
        type=Path,
        help="Folder for converted .txt files (default: INPUT_DIR/txt_output)",
    )
    parser.add_argument(
        "--merged-file",
        type=Path,
        help="Merged output file (default: INPUT_DIR/merged_output.txt)",
    )
    parser.add_argument(
        "--exclude-notes",
        action="store_true",
        help="Do not include speaker notes in the converted text",
    )
    args = parser.parse_args()

    input_dir = args.input_dir.resolve()
    if not input_dir.is_dir():
        parser.error(f"input folder does not exist: {input_dir}")

    txt_dir = args.txt_dir or input_dir / "converted_text"
    merged_file = args.merged_file or input_dir / "merged_output.txt"
    convert_and_merge(input_dir, txt_dir, merged_file, not args.exclude_notes)


if __name__ == "__main__":
    main()

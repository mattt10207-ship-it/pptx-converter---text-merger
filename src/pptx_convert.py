import argparse
from pathlib import Path
from typing import Optional

from pptx import Presentation

# --- Configuration ---
INPUT_DIR = Path("./input")           # Folder containing .pptx files
OUTPUT_DIR = Path("./output/text")    # Folder where .txt files will be saved
INCLUDE_NOTES = True                  # Set to False to skip speaker notes

def extract_text_from_pptx(pptx_path: Path, include_notes: bool = True) -> str:
    prs = Presentation(pptx_path)
    lines = []

    for idx, slide in enumerate(prs.slides, start=1):
        lines.append(f"--- Slide {idx} ---")

        # Extract text from shapes and tables
        for shape in slide.shapes:
            if shape.has_text_frame:
                text = shape.text_frame.text.strip()
                if text:
                    lines.append(text)
            elif shape.has_table:
                for row in shape.table.rows:
                    row_text = [cell.text.strip() for cell in row.cells]
                    lines.append(" | ".join(row_text))

        # Extract speaker notes
        if include_notes and slide.has_notes_slide:
            notes_frame = slide.notes_slide.notes_text_frame
            if notes_frame and notes_frame.text.strip():
                lines.append(f"[Notes]: {notes_frame.text.strip()}")

        lines.append("")  # Blank line between slides

    return "\n".join(lines)

def batch_convert(pptx_file: Optional[Path] = None) -> None:
    output_dir = OUTPUT_DIR
    output_dir.mkdir(parents=True, exist_ok=True)
    pptx_files = [pptx_file] if pptx_file else sorted(INPUT_DIR.glob("*.pptx"))

    if not pptx_files:
        print(f"No .pptx files found in {INPUT_DIR.resolve()}")
        return

    for pptx_file in pptx_files:
        # Skip temporary PowerPoint lock files (e.g., ~$presentation.pptx)
        if pptx_file.name.startswith("~$"):
            continue

        extracted_text = extract_text_from_pptx(pptx_file, INCLUDE_NOTES)
        out_file = output_dir / f"{pptx_file.stem}.txt"
        out_file.write_text(extracted_text, encoding="utf-8")
        print(f"Converted: {pptx_file.name} -> {out_file.name}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convert PowerPoint files to text.")
    parser.add_argument(
        "--file",
        type=Path,
        help="Convert only this .pptx file instead of scanning the pptx_files folder.",
    )
    args = parser.parse_args()

    if args.file:
        if not args.file.is_file():
            parser.error(f"PowerPoint file does not exist: {args.file}")
        if args.file.suffix.lower() != ".pptx":
            parser.error(f"Expected a .pptx file: {args.file}")
        batch_convert(args.file)
    else:
        batch_convert()

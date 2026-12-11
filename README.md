# PPTX Converter and Text Merger

A small Python utility for extracting text from PowerPoint presentations and merging text files into one document.

Built to preprocess multi-slide lecture decks into unified plain-text documents, optimizing context input for AI-assisted summarization and note-taking.

## Features

- Extract slide text and optional speaker notes from `.pptx` files.
- Convert one presentation or every presentation in a folder.
- Merge existing text files or run an end-to-end PowerPoint conversion and merge.
- Add source filenames as section headers in merged output.

## Project structure

```text
.
|-- input/                 Place PowerPoint files here
|-- output/
|   |-- text/              Converted and merged text output
|-- src/
|   |-- pptx_convert.py
|   |-- pptx_folder_merge.py
|   |-- textmerge.py
|-- README.md
|-- requirements.txt
```

## Requirements

- Python 3.10 or newer
- `python-pptx`

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

## Usage

Run commands from the project root.

### Convert all presentations in `input/`

```powershell
python src/pptx_convert.py
```

Converted files are written to `output/text/`.

### Convert one presentation

```powershell
python src/pptx_convert.py --file "input/My Presentation.pptx"
```

### Convert and merge a folder

```powershell
python src/pptx_folder_merge.py "C:\path\to\presentations"
```

This creates a `converted_text/` folder and `merged_output.txt` inside the selected input folder. You can choose custom destinations:

```powershell
python src/pptx_folder_merge.py "C:\path\to\presentations" --txt-dir "output\text" --merged-file "output\merged_output.txt"
```

Exclude speaker notes:

```powershell
python src/pptx_folder_merge.py "C:\path\to\presentations" --exclude-notes
```

### Merge existing text files

```powershell
python src/textmerge.py
```

The default input folder is `output/text/`, and the default merged file is `output/merged_output.txt`.

Use custom paths:

```powershell
python src/textmerge.py "C:\path\to\text-files" --merged-file "C:\path\to\merged.txt"
```

## Output format

Presentation conversion separates slides with `--- Slide N ---` headings and marks speaker notes with `[Notes]:`.

Merged output includes a filename header before the contents of each source file.

## License

Add a license if this project will be distributed.

---
name: markitdown
description: "Convert binary files (PDF, Word, Excel, PowerPoint, images, audio, EPUB, HTML, ZIP) to Markdown for reading. Trigger when user asks to read, analyze, summarize, or extract content from files with extensions: .pdf .docx .doc .xlsx .xls .pptx .ppt .jpg .jpeg .png .webp .bmp .tiff .gif .mp3 .wav .m4a .flac .epub .rtf .html .htm .csv .json .xml .zip. Use this skill to convert files to Markdown before reading their content."
---
# MarkItDown Skill

Automatically converts PDF, Word, Excel, PPT, images, audio, and other binary files to Markdown so Codex can read and understand them.

## Workflow
1. When the user requests to read or analyze a supported file format, the skill is automatically triggered.
2. The system calls the `markitdown_tool.py` script to convert the file to Markdown text.
3. The converted Markdown is returned to Codex for further reading and analysis.

## Usage
- As a tool: The skill automatically invokes the `convert_file_to_markdown` function when needed to read the above file types.
- Function signature: `convert_file_to_markdown(file_path: str) -> str`, returning the converted Markdown text.
- If conversion fails, an error message is returned.

## Notes
- Ensure the `markitdown` package is installed (`pip install markitdown`).
- See the description above for the full list of supported file extensions.
- Large files may take longer to convert; please wait patiently.
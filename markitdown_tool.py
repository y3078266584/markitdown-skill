#!/usr/bin/env python3
"""
MarkItDown Skill Wrapper
提供 convert_file_to_markdown 工具供 Codex 调用
"""
import sys
import json
from pathlib import Path

try:
    from markitdown import MarkItDown
except ImportError:
    print(json.dumps({"error": "markitdown not installed. Run: pip install markitdown"}))
    sys.exit(1)

def convert_file_to_markdown(file_path: str) -> str:
    try:
        md = MarkItDown()
        result = md.convert(file_path)
        return result.text_content
    except Exception as e:
        return f"Error converting {file_path}: {str(e)}"

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(json.dumps({"error": "Usage: python markitdown_tool.py <file_path>"}))
        sys.exit(1)
    
    file_path = sys.argv[1]
    if not Path(file_path).exists():
        print(json.dumps({"error": "File not found: " + file_path}))
        sys.exit(1)
    
    markdown = convert_file_to_markdown(file_path)
    print(json.dumps({"markdown": markdown, "source": file_path}, ensure_ascii=False))


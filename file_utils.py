"""
File writing for talon-pack generators.
Keeps a file's existing line endings, so a CRLF repo stays CRLF and an LF repo stays LF.
New files get LF.
"""
import json


def detect_newline(path) -> str:
    """Line ending of the file at path: CRLF if it has any, LF if not or if it doesn't exist."""
    try:
        with open(path, 'rb') as f:
            return '\r\n' if b'\r\n' in f.read() else '\n'
    except FileNotFoundError:
        return '\n'


def write_text(path, content: str) -> None:
    """Write content to path in UTF-8, keeping the file's existing line endings."""
    newline = detect_newline(path)
    with open(path, 'w', encoding='utf-8', newline=newline) as f:
        f.write(content)


def write_json(path, data, **kwargs) -> None:
    """json.dump data to path, keeping the file's existing line endings."""
    write_text(path, json.dumps(data, **kwargs))

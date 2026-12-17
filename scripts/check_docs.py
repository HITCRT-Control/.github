"""Check this repository's documentation files without external dependencies."""

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
TEXT_SUFFIXES = {".md", ".yml", ".yaml", ".py"}
MARKDOWN_LINK = re.compile(r"!?\[[^\]\n]*\]\((<[^>]+>|[^\s)]+)(?:\s+\"[^\"]*\")?\)")
HTML_LINK = re.compile(r"(?:src|href)=[\"']([^\"']+)[\"']")
MARKDOWN_IMAGE = re.compile(r"!\[[^\]\n]*\]\((<[^>]+>|[^\s)]+)(?:\s+\"[^\"]*\")?\)")
HTML_IMAGE = re.compile(r"<img\b[^>]*\bsrc=[\"']([^\"']+)[\"']", re.IGNORECASE)
REPOSITORY_PREFIXES = (
    "https://github.com/HITCRT-Control/.github/blob/main/",
    "https://github.com/HITCRT-Control/.github/tree/main/",
    "https://raw.githubusercontent.com/HITCRT-Control/.github/main/",
)


def check_target(source, target):
    """Resolve local links, including absolute URLs pointing to this repo."""
    target = target.strip("<>")
    if "\\" in target:
        return f"use forward slashes in Markdown paths: {target}"
    base = source.parent
    for prefix in REPOSITORY_PREFIXES:
        if target.startswith(prefix):
            target = target[len(prefix):]
            base = ROOT
            break
    else:
        if urlsplit(target).scheme or target.startswith("//"):
            return None

    path = unquote(urlsplit(target).path)
    if not path:
        return None
    destination = (ROOT / path.lstrip("/") if path.startswith("/") else base / path).resolve()
    if not destination.is_relative_to(ROOT):
        return f"link leaves repository: {target}"
    if not destination.exists():
        return f"missing link target: {target}"
    return None


def main():
    errors = []
    checked = 0
    for path in sorted(ROOT.rglob("*")):
        relative = path.relative_to(ROOT)
        if ".git" in relative.parts or "__pycache__" in relative.parts:
            continue
        if not path.is_file() or path.suffix not in TEXT_SUFFIXES:
            continue
        checked += 1
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errors.append(f"{relative}: invalid UTF-8")
            continue
        if content.startswith("\ufeff"):
            errors.append(f"{relative}: unexpected UTF-8 BOM")
        if not content.endswith("\n"):
            errors.append(f"{relative}: missing final newline")
        for number, line in enumerate(content.splitlines(), 1):
            if line.rstrip() != line:
                errors.append(f"{relative}:{number}: trailing whitespace")
        if path.suffix != ".md":
            continue
        # Ignore fenced examples and maintenance notes hidden in HTML comments.
        prose = re.sub(r"<!--.*?-->|```.*?```", "", content, flags=re.DOTALL)
        details_depth = 0
        for tag in re.findall(r"</?details\b[^>]*>", prose, re.IGNORECASE):
            details_depth += -1 if tag.startswith("</") else 1
            if details_depth < 0:
                errors.append(f"{relative}: closing details tag has no opening tag")
                break
        if details_depth > 0:
            errors.append(f"{relative}: unclosed details block")
        targets = MARKDOWN_LINK.findall(prose) + HTML_LINK.findall(prose)
        for target in targets:
            error = check_target(path, target)
            if error:
                errors.append(f"{relative}: {error}")
        for target in MARKDOWN_IMAGE.findall(prose) + HTML_IMAGE.findall(prose):
            image_target = target.strip("<>")
            if image_target.startswith(REPOSITORY_PREFIXES):
                errors.append(
                    f"{relative}: use a relative path for repository image: {image_target}"
                )
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Checked {checked} text files; local documentation links and image references passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

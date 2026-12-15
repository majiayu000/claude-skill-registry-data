#!/usr/bin/env python3
"""Extract private, numbered CV lines locally. The output is unredacted source material."""

import argparse
from io import BytesIO
import os
from pathlib import Path
import shutil
import subprocess
import sys
from xml.parsers import expat
import zipfile
import zlib

MAX_INPUT = 16 * 1024 * 1024
MAX_XML = 4 * 1024 * 1024
MAX_TEXT = 1024 * 1024
WORD = {
    "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "http://purl.oclc.org/ooxml/wordprocessingml/main",
}


def docx_text(raw):
    """Read only the main document in XML order, including table cells."""
    parts = []
    reading = False

    def start(name, attrs):
        nonlocal reading
        ns, _, tag = name.rpartition("|")
        if ns in WORD:
            if tag == "t":
                reading = True
            elif tag in ("p", "br", "cr"):
                parts.append("\n")
            elif tag == "tab":
                parts.append("\t")

    def end(name):
        nonlocal reading
        if name.rpartition("|")[2] == "t":
            reading = False

    def reject_doctype(*args):
        raise ValueError("Unsupported DOCX document type declaration")

    # Stream character data and reject DTDs before processing any entities.
    parser = expat.ParserCreate(namespace_separator="|")
    parser.StartDoctypeDeclHandler = reject_doctype
    parser.StartElementHandler = start
    parser.EndElementHandler = end
    parser.CharacterDataHandler = lambda text: parts.append(text) if reading else None
    try:
        with zipfile.ZipFile(BytesIO(raw)) as archive:
            names = archive.namelist()
            if len(names) > 2048 or names.count("word/document.xml") != 1:
                raise ValueError("Expected a single DOCX document body")
            body = archive.getinfo("word/document.xml")
            if body.file_size > MAX_XML:
                raise ValueError("DOCX document body exceeds 4 MiB")
            if body.compress_type not in (zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED):
                raise ValueError("Unsupported DOCX compression")
            parser.Parse(archive.read(body), True)
    except (zipfile.BadZipFile, expat.ExpatError, RuntimeError, zlib.error, EOFError, LookupError) as exc:
        raise ValueError("Cannot read DOCX. Export a fresh DOCX or UTF-8 text file.") from exc
    return "".join(parts)


def pdf_text(raw):
    tool = shutil.which("pdftotext")
    if tool:
        try:
            # Feed bytes via stdin so filenames never become converter options.
            result = subprocess.run(
                [tool, "-enc", "UTF-8", "-nopgbrk", "-", "-"], input=raw,
                stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, check=True, timeout=20,
            )
            return result.stdout.decode("utf-8")
        except (OSError, UnicodeError, subprocess.SubprocessError) as exc:
            raise ValueError("PDF conversion failed. Export an unlocked text copy.") from exc

    try:
        from pypdf import PdfReader
    except ImportError as exc:
        raise ValueError("PDF needs local pdftotext or pypdf. You can also use UTF-8 text.") from exc
    try:
        reader = PdfReader(BytesIO(raw))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    except Exception as exc:  # Parser exception types vary across pypdf versions.
        raise ValueError("PDF conversion failed. Export an unlocked text copy.") from exc


def extract(path: Path) -> str:
    """Return stable references for the nonblank lines of this extraction."""
    path = path.expanduser()
    if not path.is_file():
        raise ValueError("Choose an existing CV file")
    with path.open("rb") as source:
        raw = source.read(MAX_INPUT + 1)
    if len(raw) > MAX_INPUT:
        raise ValueError("CV exceeds 16 MiB")
    ext = path.suffix.lower()
    if ext in (".txt", ".md", ".markdown"):
        try:
            text = raw.decode("utf-8-sig")
        except UnicodeError as exc:
            raise ValueError("Save the CV as UTF-8 text") from exc
    elif ext == ".docx":
        text = docx_text(raw)
    elif ext == ".pdf":
        text = pdf_text(raw)
    else:
        raise ValueError("Use TXT, Markdown, DOCX or a text PDF")
    if len(text) > MAX_TEXT:
        raise ValueError("Extracted text exceeds the CV size limit")
    if any(ord(c) < 32 and c not in "\t\r\n\f" for c in text):
        raise ValueError("Unreadable control characters. Export clean UTF-8 text.")
    if not any(c.isalnum() for c in text):
        raise ValueError("No readable text. For a scan, use local OCR or paste the CV text.")
    lines = (line.strip() for line in text.splitlines() if line.strip())
    return "".join(f"L{i}: {line}\n" for i, line in enumerate(lines, 1))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cv", type=Path, help="TXT, Markdown, DOCX or text PDF")
    parser.add_argument("--out", type=Path, help="create a new private file instead of printing")
    args = parser.parse_args(argv)
    try:
        result = extract(args.cv)
        if args.out:
            target = args.out.expanduser()
            target.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
            fd = os.open(target, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
            with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
                stream.write(result)
        else:
            sys.stdout.write(result)
    except FileExistsError:
        parser.error("Output already exists. Choose a new --out path.")
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()

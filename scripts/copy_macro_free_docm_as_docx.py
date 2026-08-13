#!/usr/bin/env python3
"""Make a DOCX working copy of a macro-free DOCM without changing other parts."""

from __future__ import annotations

import argparse
import sys
import zipfile
from pathlib import Path


MACRO_CT = b"application/vnd.ms-word.document.macroEnabled.main+xml"
DOCX_CT = b"application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"


def convert(source: Path, output: Path, force: bool) -> None:
    if source.suffix.lower() != ".docm":
        raise ValueError("source must be a .docm file")
    if output.suffix.lower() != ".docx":
        raise ValueError("output must be a .docx file")
    if output.exists() and not force:
        raise FileExistsError(f"output exists: {output}")

    with zipfile.ZipFile(source, "r") as archive:
        names = archive.namelist()
        if any(name.lower().endswith("/vbaproject.bin") for name in names):
            raise ValueError("DOCM contains VBA; preserve it as .docm instead")
        content_types = archive.read("[Content_Types].xml")
        if content_types.count(MACRO_CT) != 1:
            raise ValueError("expected exactly one macro-enabled main document content type")

        output.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(output, "w") as written:
            for info in archive.infolist():
                data = archive.read(info.filename)
                if info.filename == "[Content_Types].xml":
                    data = data.replace(MACRO_CT, DOCX_CT)
                written.writestr(info, data)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()
    try:
        convert(args.source, args.output, args.force)
    except (ValueError, FileExistsError, KeyError, zipfile.BadZipFile) as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(2) from exc


if __name__ == "__main__":
    main()

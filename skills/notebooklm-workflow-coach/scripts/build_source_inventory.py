#!/usr/bin/env python3
"""Build a NotebookLM-ready source inventory from URLs, file paths, or notes."""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import urllib.parse
from dataclasses import asdict, dataclass
from pathlib import Path


URL_RE = re.compile(r"^https?://", re.IGNORECASE)
DRIVE_RE = re.compile(r"(drive|docs)\.google\.com", re.IGNORECASE)
VIDEO_RE = re.compile(r"(youtube\.com|youtu\.be|vimeo\.com)", re.IGNORECASE)


@dataclass
class Source:
    source: str
    type: str
    title: str
    notebooklm_ready: str
    sensitivity: str
    role: str
    notes: str


def classify(value: str) -> str:
    if URL_RE.match(value):
        if DRIVE_RE.search(value):
            return "google-link"
        if VIDEO_RE.search(value):
            return "video-url"
        return "web-url"
    suffix = Path(value).suffix.lower()
    if suffix in {".pdf"}:
        return "pdf"
    if suffix in {".doc", ".docx", ".gdoc", ".md", ".txt"}:
        return "document"
    if suffix in {".xls", ".xlsx", ".csv", ".gsheet"}:
        return "spreadsheet"
    if suffix in {".ppt", ".pptx", ".gslides"}:
        return "slides"
    if suffix in {".png", ".jpg", ".jpeg", ".webp"}:
        return "image"
    return "note-or-unknown"


def title_for(value: str) -> str:
    if URL_RE.match(value):
        parsed = urllib.parse.urlparse(value)
        tail = parsed.path.rstrip("/").split("/")[-1]
        return urllib.parse.unquote(tail) if tail else parsed.netloc
    name = Path(value).name
    return name or value[:60]


def readiness(source_type: str, value: str) -> str:
    if source_type in {"web-url", "video-url", "pdf", "document", "slides"}:
        return "likely"
    if source_type == "spreadsheet":
        return "prepare-summary-first"
    if source_type == "google-link":
        return "depends-on-permission"
    if os.path.exists(value):
        return "check-format"
    return "needs-review"


def build(values: list[str], default_sensitivity: str, default_role: str) -> list[Source]:
    rows: list[Source] = []
    for raw in values:
        value = raw.strip()
        if not value:
            continue
        source_type = classify(value)
        rows.append(
            Source(
                source=value,
                type=source_type,
                title=title_for(value),
                notebooklm_ready=readiness(source_type, value),
                sensitivity=default_sensitivity,
                role=default_role,
                notes="Review access, copyright, and whether this source needs cleaning before upload.",
            )
        )
    return rows


def write_markdown(rows: list[Source], path: str) -> None:
    lines = [
        "# Source Inventory",
        "",
        "| Source | Type | Title | NotebookLM Ready | Sensitivity | Role | Notes |",
        "|---|---|---|---|---|---|---|",
    ]
    for row in rows:
        lines.append(
            "| "
            + " | ".join(
                [
                    row.source.replace("|", "\\|"),
                    row.type,
                    row.title.replace("|", "\\|"),
                    row.notebooklm_ready,
                    row.sensitivity,
                    row.role,
                    row.notes.replace("|", "\\|"),
                ]
            )
            + " |"
        )
    Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_csv(rows: list[Source], path: str) -> None:
    with open(path, "w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(asdict(rows[0]).keys()) if rows else list(Source.__dataclass_fields__))
        writer.writeheader()
        for row in rows:
            writer.writerow(asdict(row))


def main() -> int:
    parser = argparse.ArgumentParser(description="Build a source inventory for NotebookLM and Codex workflows.")
    parser.add_argument("sources", nargs="*", help="URLs, file paths, or short source notes")
    parser.add_argument("--from-file", help="Read one source per line from a UTF-8 text file")
    parser.add_argument("--sensitivity", default="unknown", help="Default sensitivity label")
    parser.add_argument("--role", default="evidence", help="Default role for each source")
    parser.add_argument("--json", dest="json_path", help="Write JSON output")
    parser.add_argument("--csv", dest="csv_path", help="Write CSV output")
    parser.add_argument("--markdown", dest="markdown_path", help="Write Markdown output")
    args = parser.parse_args()

    values = list(args.sources)
    if args.from_file:
        values.extend(Path(args.from_file).read_text(encoding="utf-8").splitlines())

    rows = build(values, args.sensitivity, args.role)

    if args.json_path:
        Path(args.json_path).write_text(json.dumps([asdict(row) for row in rows], ensure_ascii=False, indent=2), encoding="utf-8")
    if args.csv_path:
        write_csv(rows, args.csv_path)
    if args.markdown_path:
        write_markdown(rows, args.markdown_path)
    if not any([args.json_path, args.csv_path, args.markdown_path]):
        print(json.dumps([asdict(row) for row in rows], ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

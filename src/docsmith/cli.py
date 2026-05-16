"""Command-line interface for docsmith."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

from .audit import audit_markdown
from .scaffold import ProjectProfile, render_readme


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="docsmith",
        description="Scaffold and audit practical project documentation.",
    )
    subcommands = parser.add_subparsers(dest="command", required=True)

    new_parser = subcommands.add_parser("new-readme", help="create a README from project inputs")
    new_parser.add_argument("path", type=Path)
    new_parser.add_argument("--name", required=True)
    new_parser.add_argument("--summary", required=True)
    new_parser.add_argument("--install", default="python -m pip install -e .")
    new_parser.add_argument("--usage", default="python -m your_tool --help")

    audit_parser = subcommands.add_parser("audit", help="audit a markdown file")
    audit_parser.add_argument("path", type=Path)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        if args.command == "new-readme":
            return _new_readme(args.path, args.name, args.summary, args.install, args.usage)
        if args.command == "audit":
            return _audit(args.path)
    except OSError as exc:
        print(f"docsmith: {exc}", file=sys.stderr)
        return 1

    parser.error("unknown command")
    return 2


def _new_readme(path: Path, name: str, summary: str, install: str, usage: str) -> int:
    profile = ProjectProfile(name=name, summary=summary, install=install, usage=usage)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render_readme(profile), encoding="utf-8")
    print(f"created {path}")
    return 0


def _audit(path: Path) -> int:
    findings = audit_markdown(path)
    if not findings:
        print(f"ok: {path}")
        return 0
    for finding in findings:
        print(finding.format())
    return 1


if __name__ == "__main__":
    raise SystemExit(main())


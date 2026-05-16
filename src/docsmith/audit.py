"""Small markdown documentation checks."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re

HEADING_PATTERN = re.compile(r"^(#{1,6})\s+(.+)$")


@dataclass(frozen=True)
class AuditFinding:
    """A documentation quality finding."""

    code: str
    message: str
    line: int | None = None

    def format(self) -> str:
        location = f":{self.line}" if self.line is not None else ""
        return f"{self.code}{location} {self.message}"


def audit_markdown(path: str | Path) -> list[AuditFinding]:
    """Audit a markdown file for a few high-signal documentation issues."""

    text = Path(path).read_text(encoding="utf-8")
    lines = text.splitlines()
    findings: list[AuditFinding] = []

    if not lines or not lines[0].startswith("# "):
        findings.append(AuditFinding("DOC001", "document should start with a level-one heading", 1))

    heading_levels: list[tuple[int, int]] = []
    for index, line in enumerate(lines, start=1):
        if len(line) > 120:
            findings.append(AuditFinding("DOC002", "line is longer than 120 characters", index))
        match = HEADING_PATTERN.match(line)
        if match:
            heading_levels.append((len(match.group(1)), index))

    for (previous_level, _), (current_level, line) in zip(heading_levels, heading_levels[1:]):
        if current_level > previous_level + 1:
            findings.append(AuditFinding("DOC003", "heading levels should not skip", line))

    required_sections = {"install", "usage", "license"}
    present_sections = {
        match.group(2).strip().lower()
        for line in lines
        if (match := HEADING_PATTERN.match(line))
    }
    for section in sorted(required_sections - present_sections):
        findings.append(AuditFinding("DOC004", f"missing recommended section: {section}"))

    return findings


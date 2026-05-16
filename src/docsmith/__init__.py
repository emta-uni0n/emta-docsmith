"""docsmith public API."""

from .audit import AuditFinding, audit_markdown
from .scaffold import ProjectProfile, render_readme

__all__ = [
    "AuditFinding",
    "ProjectProfile",
    "audit_markdown",
    "render_readme",
]


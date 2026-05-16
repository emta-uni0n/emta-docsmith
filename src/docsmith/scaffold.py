"""README scaffolding helpers."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ProjectProfile:
    """Inputs used to generate a practical project README."""

    name: str
    summary: str
    install: str = "python -m pip install -e ."
    usage: str = "Run the CLI with --help to see available commands."
    license_name: str = "MIT"


def render_readme(profile: ProjectProfile) -> str:
    """Render a concise README from a project profile."""

    return "\n".join(
        [
            f"# {profile.name}",
            "",
            profile.summary.strip(),
            "",
            "## Install",
            "",
            "```bash",
            profile.install.strip(),
            "```",
            "",
            "## Usage",
            "",
            "```bash",
            profile.usage.strip(),
            "```",
            "",
            "## Development",
            "",
            "```bash",
            "python -m pytest",
            "```",
            "",
            "## License",
            "",
            profile.license_name,
            "",
        ]
    )


from docsmith.audit import audit_markdown


def test_audit_accepts_basic_readme(tmp_path):
    readme = tmp_path / "README.md"
    readme.write_text(
        "# Demo\n\nSummary.\n\n## Install\n\n`pip install demo`\n\n## Usage\n\n`demo`\n\n## License\n\nMIT\n",
        encoding="utf-8",
    )

    assert audit_markdown(readme) == []


def test_audit_reports_missing_title_and_sections(tmp_path):
    readme = tmp_path / "README.md"
    readme.write_text("Demo\n", encoding="utf-8")

    findings = audit_markdown(readme)

    assert {finding.code for finding in findings} == {"DOC001", "DOC004"}


def test_audit_reports_skipped_heading_levels(tmp_path):
    readme = tmp_path / "README.md"
    readme.write_text(
        "# Demo\n\n### Too Deep\n\n## Install\n\nx\n\n## Usage\n\nx\n\n## License\n\nMIT\n",
        encoding="utf-8",
    )

    assert any(finding.code == "DOC003" for finding in audit_markdown(readme))


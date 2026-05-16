from docsmith.cli import main


def test_cli_creates_readme(tmp_path, capsys):
    readme = tmp_path / "README.md"

    assert (
        main(
            [
                "new-readme",
                str(readme),
                "--name",
                "Demo",
                "--summary",
                "A useful demo.",
                "--usage",
                "demo --help",
            ]
        )
        == 0
    )

    assert "created" in capsys.readouterr().out
    assert readme.read_text(encoding="utf-8").startswith("# Demo")


def test_cli_audit_returns_success_for_good_readme(tmp_path, capsys):
    readme = tmp_path / "README.md"
    readme.write_text(
        "# Demo\n\nSummary.\n\n## Install\n\nx\n\n## Usage\n\nx\n\n## License\n\nMIT\n",
        encoding="utf-8",
    )

    assert main(["audit", str(readme)]) == 0
    assert "ok:" in capsys.readouterr().out


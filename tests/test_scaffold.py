from docsmith.scaffold import ProjectProfile, render_readme


def test_render_readme_includes_core_sections():
    readme = render_readme(
        ProjectProfile(
            name="Demo",
            summary="A useful demo project.",
            install="pip install demo",
            usage="demo --help",
        )
    )

    assert readme.startswith("# Demo")
    assert "## Install" in readme
    assert "pip install demo" in readme
    assert "## Usage" in readme
    assert "demo --help" in readme
    assert "## License" in readme


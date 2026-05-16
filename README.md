# emta-docsmith

`emta-docsmith` is a documentation helper for small tools and open-source projects. It
generates practical README scaffolds and audits markdown for a few high-signal issues that
make public repos harder to understand.

## Features

- Generate a clean README from project metadata
- Check markdown for a top-level title, required sections, long lines, and skipped headings
- Return simple findings that work well in local scripts or CI
- Stay dependency-free at runtime

## Install

```bash
python -m pip install -e ".[dev]"
```

## Usage

Create a README:

```bash
docsmith new-readme README.md \
  --name emta-example \
  --summary "A compact developer tool." \
  --usage "emta-example --help"
```

Audit documentation:

```bash
docsmith audit README.md
```

## Development

```bash
python -m pip install -e ".[dev]"
python -m pytest
python -m ruff check .
```

## License

MIT


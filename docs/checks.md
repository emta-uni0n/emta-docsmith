# Documentation Checks

DocSmith focuses on checks that catch common public-repo polish issues without becoming a
full markdown linter.

- `DOC001`: the document should start with a level-one heading.
- `DOC002`: lines should stay under 120 characters.
- `DOC003`: heading levels should not skip.
- `DOC004`: recommended sections are missing.

These checks are intentionally small so they can be used before a release, during portfolio
polish, or inside a lightweight CI job.


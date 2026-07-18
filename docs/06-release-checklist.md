# Release checklist

- Update the version in `metadata.json`, `CITATION.cff`, `.zenodo.json`, and `pyproject.toml`.
- Run structural and JSON Schema validation.
- Run tests.
- Generate `manifest.json` and verify checksums.
- Confirm record counts.
- Review all free-text fields for private or restricted information.
- Confirm synthetic and inferred records are labelled.
- Update the changelog.
- Create a signed Git tag.
- Archive the release and add its DOI.

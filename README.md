# TELLTALE

TELLTALE is the repository for the stylometric analysis interface foundation. The current source tree contains the application stylesheet and repository metadata. The analysis engine and command-line processing code are not part of this repository.

## Current files

- `app/globals.css`: global interface styles
- `.github/workflows/`: repository validation
- `tests/`: structural checks

## Validation

Run the stylesheet checks with:

```sh
python -m pip install pytest
pytest
```

## Security

Do not include private investigative text, credentials, or personal records in public issues. Use the private reporting process in `SECURITY.md`.

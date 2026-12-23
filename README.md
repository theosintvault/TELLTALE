# TELLTALE

TELLTALE is a text-analysis tool from The OSINT Vault.

The live interface is available at [theosintvault.io/telltale](https://theosintvault.io/telltale).

## This repository

This repository currently contains the interface stylesheet and repository checks. It does not contain the text-analysis engine or command-line processing implementation. The presence of this repository should not be read as evidence that the full application source is published here.

For current functionality, use the live tool and its on-page documentation. Do not infer capabilities from this repository's structural tests.

## Repository checks

Install the test dependency and run the checks:

```sh
python -m pip install pytest
pytest
```

## Security

Do not include private investigative text, credentials, or personal records in public issues. Use the private reporting process described in [SECURITY.md](SECURITY.md).

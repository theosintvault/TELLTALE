# TELLTALE

TELLTALE is a text-analysis tool from The OSINT Vault.

The live application is at https://theosintvault.io/telltale. Its production source is maintained in the separate website workspace. This repository does not contain that application and does not deploy it.

The production page is a self-contained HTML file. The detector, report output, interface, and CSS are in that file. One external script handles the text-roll effect.

## Files in this repository

- `app/globals.css`: stylesheet snapshot used by the style check.
- `.github/workflows/ci.yml`: stylesheet validation.
- `.github/ISSUE_TEMPLATE/feature_request.yml`: feature request form.
- `tests/test_stylesheet.py`: stylesheet test.
- `SECURITY.md`: security reporting instructions.

Use the live page for the current tool. Use this repository for the stylesheet snapshot and its checks.

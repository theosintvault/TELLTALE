# TELLTALE

> Note: This repository tracks documentation, stylesheet checks, and issue reports for TELLTALE. The web application runs at https://theosintvault.io/telltale and its frontend source is not hosted here.

TELLTALE is a text-analysis tool from The OSINT Vault.

## Production application

The production application is a self-contained HTML file. Its detector engine, report generator, interface, and CSS are inline. One external script provides a cosmetic text-roll effect.

The production source is maintained in the separate website workspace and deployed through the Cloudflare Pages project `theosintvault`. This repository is not the production application source and does not deploy the live application.

## This repository

- `app/globals.css`: stylesheet snapshot used by the repository's style check.
- `.github/workflows/ci.yml`: stylesheet validation workflow.
- `.github/ISSUE_TEMPLATE/feature_request.yml`: feature request form.
- `tests/test_stylesheet.py`: stylesheet test.
- `README.md`, `SECURITY.md`, `LICENSE`: project documentation, security reporting, and license.

Use the live tool for current functionality: https://theosintvault.io/telltale

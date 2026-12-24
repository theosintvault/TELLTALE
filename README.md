# TELLTALE

TELLTALE is a text-analysis tool from The OSINT Vault.

The live interface is available at [theosintvault.io/telltale](https://theosintvault.io/telltale).

## Application and deployment

The production application is a self-contained HTML file. The detector engine, report generator, user interface, and CSS are contained inline in that file. The only external script provides a cosmetic text-roll effect.

The production source is maintained in the separate website workspace and deployed through the Cloudflare Pages project `theosintvault`. That workspace and Cloudflare Pages deployment history are the production source of truth.

This repository is not the production application source and does not build or deploy the live application. Do not use an older duplicate HTML snapshot or attempt to build a container image from this repository.

## This repository

This repository contains the interface stylesheet and repository checks. It does not contain the production detector engine or report generator. The presence of this repository should not be read as evidence that the full application source is published here.

For current functionality, use the live tool and its on-page documentation. Do not infer capabilities from this repository's structural tests.

## Repository checks

Install the test dependency and run the checks:

```sh
python -m pip install pytest
pytest
```

## Security

Do not include private investigative text, credentials, or personal records in public issues. Use the private reporting process described in [SECURITY.md](SECURITY.md).

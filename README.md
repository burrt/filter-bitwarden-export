# Bitwarden CSV filter

## Overview

Replaces a Bitwarden CSV export **in place**, keeping only `type`, `name`,
`fields`, `login_uri` and `login_username`.

All URIs are preserved - **this could mean passwords and PII could be exposed**.

```sh
python3 filter_vault.py vault.csv
```

Requires Python 3.9+ and no packages. **No** backup is created.
The script reads one complete row at a time, including any password.
Keep the result private. Custom `fields` can contain secrets.

## Tests

```sh
python3 -m unittest -v
```

## How this can be used

I created this script as Bitwarden doesn't have a way to only export certain fields in the vault export.
CSV was used as it is most readable to observe the different sets of data visually for a broad audience.
I created a scheduled task in ChatGPT to then cross-references my accounts against government advisories,
official company disclosures and verified breach databases each week, notifying me only when a relevant breach is identified.

The idea of this tool is to have a script for AI platforms to use safely with deterministic results that we can review.
I hope this is helpful to other people! There are other scripts and tools that are much more sophisticated but
this was intentionally left simple to reduce the vulnerability surface area and readability for humans.

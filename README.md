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

The idea of this tool is to have a script for AI platforms to use safely with deterministic results that we can review.

## Tests

```sh
python3 -m unittest -v
```

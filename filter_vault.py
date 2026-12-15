"""
Keep five columns in a Bitwarden CSV export, replacing the file in place.

https://bitwarden.com/en-gb/help/condition-bitwarden-import/
"""

import argparse
import csv
import pathlib
import tempfile
from typing import IO

_COLUMNS = ("type", "name", "fields", "login_uri", "login_username")


def _copy_columns(source: IO[str], output: IO[str]) -> None:
    """Write the selected columns in their original order."""
    reader = csv.reader(source, strict=True)
    writer = csv.writer(output)
    header = next(reader, None)
    if not header or any(header.count(name) != 1 for name in _COLUMNS):
        raise ValueError("Missing or duplicate Bitwarden columns.")

    indices = [i for i, name in enumerate(header) if name in _COLUMNS]
    writer.writerow(header[i] for i in indices)
    for row in reader:
        # A missing comma could shift a password into the username column.
        if len(row) != len(header):
            raise ValueError(f"Wrong column count on line {reader.line_num}.")
        writer.writerow(row[i] for i in indices)
        # Release the full row before reading the next one.
        del row


def filter_vault(path: pathlib.Path) -> None:
    """Replace the export only after the filtered CSV is complete."""
    output = tempfile.NamedTemporaryFile(
        mode="w", encoding="utf-8", newline="",
        dir=path.parent, suffix=".csv", delete=False,
    )
    filtered = pathlib.Path(output.name)
    try:
        with output, path.open(encoding="utf-8-sig", newline="") as source:
            _copy_columns(source, output)
        filtered.replace(path)
    finally:
        filtered.unlink(missing_ok=True)


def main() -> None:
    """Filter the CSV supplied on the command line."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=pathlib.Path)
    args = parser.parse_args()
    try:
        filter_vault(args.path.resolve(strict=True))
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()

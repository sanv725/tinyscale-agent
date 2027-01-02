# Local CSV and API checks

Run from this folder with Node.js 20+. The five commands in the first table exit 1 because each fixture contains a change or a validation failure. Inspect the JSON on stdout or stderr to distinguish differences, validation results and errors.

| Task | Command | Expected result |
| --- | --- | --- |
| Compare CSV files by ID | `npx -y tinyscale@0.26.0 diff compare before.csv after.csv --key id` | 1 addition, 1 removal, 1 modification |
| Find malformed CSV rows | `npx -y tinyscale@0.26.0 csv validate uneven.csv` | `column_count` on stderr. The third line has an extra field. |
| Validate integers before importing | `npx -y tinyscale@0.26.0 import check quantity.csv --schema quantity.schema.json` | 1 valid, 1 invalid on row 3 |
| Detect breaking JSON Schema changes | `npx -y tinyscale@0.26.0 contract check --before old.json --after new.json` | A newly required request field |
| Check an OpenAPI change | `npx -y tinyscale@0.26.0 contract check --before openapi-before.json --after openapi-after.json` | POST /orders now rejects an empty object |

## Reconcile a multiline export

A naive split on commas or line breaks changes the record count. Read IDs as strings so `001` and `1` stay distinct. These three synthetic records include a quoted comma, a line break in a field and a reordered row. Run the commands individually and check both the exit code and JSON.

```sh
npx -y tinyscale@0.26.0 diff compare quoted-before.csv quoted-after.csv --key id
npx -y tinyscale@0.26.0 diff compare quoted-before.csv duplicate.csv --key id
```

The first comparison exits 1 with `differences_found`. It adds `003`, removes `002`, changes `001` and leaves `1` alone. The CLI reports counts and sample row positions. You can verify the IDs in the files. The second exits 2 with `duplicate_key` on stderr. Stop the import and resolve the repeated `001` upstream. A dictionary that silently keeps the last row would discard information.

## Decide whether a migration can ship

Run the OpenAPI command in the table with the deployed version first. The new request body requires `quantity`. An empty object used to pass and now fails for `POST /orders`. Swap the two filenames to reproduce the reverse change. It returns `compatible` and exits 0. An unknown result needs review. Keep these examples local with the [offline installation instructions](../README.md#check-the-package-before-using-private-files).

For a recurring export or a pull request see [the Actions examples](../actions). To reproduce the 100k comparison, create a fresh Python 3.12 virtual environment with csv-diff==1.2 and duckdb==1.4.4. Install tinyscale@0.26.0 in a separate trusted Node project with npm install --ignore-scripts. Run `python benchmark.py /absolute/path/to/node_modules/tinyscale/dist/tinyscale.mjs` with Node 20+ on PATH and a native engine supported host. It generates only synthetic unique IDs and nonempty values.

Install the ten project skills with `npx -y tinyscale@0.26.0 setup` from your project root. In a fresh Codex or Claude Code session try “Compare before.csv and after.csv by ID, ignoring row order.” Keep private files local.

## Reconcile payments against a ledger

Run `npx -y tinyscale@0.26.0 reconcile orders.csv ledger.ndjson --rules reconcile.json` in this folder. Expect two balanced groups and exit 0. The first order's 10.00 charge and −2.50 refund match 7.50. In a copy, change the refund to −2.51 for one mismatch or repeat its row to flag an ambiguous entry. Both changes give exit 1. Keep real exports local.

## Clean duplicate orders

Run `npx -y tinyscale@0.26.0 clean messy-orders.csv --rules clean.json` for a preview. Records 1 and 3 stay distinct and 2 duplicates 1. Add `--out cleaned.csv` for a new copy, then reconcile cleaned.csv against ledger.ndjson using reconcile.json. Changing one duplicate's amount should block the entire write with exit 1.

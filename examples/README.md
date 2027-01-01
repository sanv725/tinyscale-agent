# Local CSV and API checks

Run from this folder with Node.js 20+. All five examples include a deliberate change or bad input. All five examples exit 1. Inspect the JSON on stdout or stderr to distinguish differences, validation results and errors.

| Task | Command | Expected result |
| --- | --- | --- |
| Compare CSV files by ID | `npx -y tinyscale@0.23.0 diff compare before.csv after.csv --key id` | 1 addition, 1 removal, 1 modification |
| Find malformed CSV rows | `npx -y tinyscale@0.23.0 csv validate uneven.csv` | `column_count` on stderr. The third line has an extra field. |
| Validate integers before importing | `npx -y tinyscale@0.23.0 import check quantity.csv --schema quantity.schema.json` | 1 valid, 1 invalid on row 3 |
| Detect breaking JSON Schema changes | `npx -y tinyscale@0.23.0 contract check --before old.json --after new.json` | A newly required request field |
| Check an OpenAPI change | `npx -y tinyscale@0.23.0 contract check --before openapi-before.json --after openapi-after.json` | POST /orders now rejects an empty object |

For a recurring export or a pull request see [the Actions examples](../actions). To reproduce the 100k comparison, create a fresh Python 3.12 virtual environment with csv-diff==1.2 and duckdb==1.4.4. Install tinyscale@0.23.0 in a separate trusted Node project with npm install --ignore-scripts. Run `python benchmark.py /absolute/path/to/node_modules/tinyscale/dist/tinyscale.mjs` with Node 20+ on PATH and a native engine supported host. It generates only synthetic unique IDs and nonempty values.

Install the eight project skills with `npx -y tinyscale@0.23.0 setup` from your project root. In a fresh Codex or Claude Code session try “Compare before.csv and after.csv by ID, ignoring row order.” Keep private files local.

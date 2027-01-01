# Local CSV and API checks

Run from this folder with Node.js 20+. All four examples include a deliberate change or bad input. All four examples exit 1. Inspect the JSON on stdout or stderr to distinguish differences, validation results and errors.

| Task | Command | Expected result |
| --- | --- | --- |
| Compare CSV files by ID | `npx -y tinyscale@0.22.0 diff compare before.csv after.csv --key id` | 1 addition, 1 removal, 1 modification |
| Find malformed CSV rows | `npx -y tinyscale@0.22.0 csv validate uneven.csv` | `column_count` on stderr. The third line has an extra field. |
| Validate integers before importing | `npx -y tinyscale@0.22.0 import check quantity.csv --schema quantity.schema.json` | 1 valid, 1 invalid on row 3 |
| Detect breaking JSON Schema changes | `npx -y tinyscale@0.22.0 contract check --before old.json --after new.json` | A newly required request field |

Install the eight project skills with `npx -y tinyscale@0.22.0 setup` from your project root. In a fresh Codex or Claude Code session try “Compare before.csv and after.csv by ID, ignoring row order.” Keep private files local.

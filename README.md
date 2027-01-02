# TinyScale · CSV diff by ID, CSV validation and OpenAPI breaking changes

Compare two exports locally, ignoring row order and preserving text IDs like `001`. Node.js 20+ and permission to run npm packages are enough. No signup, uploads, skills or MCP setup for these checks.

```sh
npx -y tinyscale@0.26.0 diff compare before.csv after.csv --key id
```

From the [example directory](https://github.com/sanv725/tinyscale-agent/tree/main/examples), the result includes

```json
{"status":"differences_found","added":1,"removed":1,"modified":1,"unchanged":0}
```

Exit 1 with `differences_found` means changes were found. Validate the JSON status before accepting a nonzero exit. For a first run npm downloads and caches the package. For private files keep the command local.

```sh
npx -y tinyscale@0.26.0 csv validate uneven.csv
npx -y tinyscale@0.26.0 contract check --before old.json --after new.json
npx -y tinyscale@0.26.0 try import
```

[Compare csv-diff and TinyDiff](https://tinyscale.io/guides/csv-diff-vs-tinydiff) · [Python](https://tinyscale.io/guides/python-csv-comparison) · [DuckDB](https://tinyscale.io/guides/duckdb-vs-tinydiff) · [OpenAPI](https://tinyscale.io/guides/openapi-breaking-changes) · [GitHub Actions and project scripts](https://github.com/sanv725/tinyscale-agent/tree/main/actions)

For a nightly export, check the CSV structure before matching rows by key. For a schema migration, put the deployed request schema first and block breaking changes. Start with the [runnable examples](https://github.com/sanv725/tinyscale-agent/tree/main/examples).

## Check the package before using private files

Start with the [quoted CSV and duplicate ID examples](https://github.com/sanv725/tinyscale-agent/tree/main/examples#reconcile-a-multiline-export). The inputs are synthetic. To inspect what ships, run the following in a disposable folder before opening your own data.

```sh
npm view tinyscale@0.26.0 dist.integrity scripts
npm pack --ignore-scripts tinyscale@0.26.0
```

Review the archive and the [npm publication record](https://www.npmjs.com/package/tinyscale). Pin the version you reviewed. For the checks below, install once in a clean folder without lifecycle scripts or optional image codecs. The install needs registry access. Then disconnect the network and run the installed CLI from that folder.

```sh
npm install --ignore-scripts --omit=optional --save-exact tinyscale@0.26.0
node node_modules/tinyscale/dist/tinyscale.mjs diff compare quoted-before.csv quoted-after.csv --key id
node node_modules/tinyscale/dist/tinyscale.mjs contract check --before openapi-before.json --after openapi-after.json
```

Copy the synthetic examples into that folder first. Both commands exit 1 on these fixtures. The CSV has one unchanged record, and the API change breaks an empty request. See the [reproduction steps](https://github.com/sanv725/tinyscale-agent/tree/main/examples). For private data, keep paths and results on the machine. The hosted marketplace connector sends approved sample inputs to TinyScale.

## Offline agent setup

From a trusted project root, run one command with Node.js 20+.

```sh
npx -y tinyscale@0.26.0 setup
```

Start a new Codex or Claude Code session. Ask it to compare two CSVs by ID, flag bad rows or review a JSON Schema change. Setup copies the CLI under `.tinyscale/cli` and ten task skills under both `.agents/skills` and `.claude/skills`. It needs no account and changes no global settings, project dependencies or MCP configuration. It skips matching files and refuses conflicts. Review existing copies before replacing old skills. Run setup on each machine. Image processing needs Node 22+ and optional sharp, available through the regular npm command.

Run `node .tinyscale/cli/0.26.0/tinyscale.mjs diff doctor` to check the engine. Release packages include a digest-checked native Blood engine for Apple silicon and x64 Linux with glibc 2.39 or newer. Other hosts use the portable parser with a 10,000-row limit per CSV. No compiler or install hook is needed.

For an offline-only MCP connection, set the stdio command to `node` and arguments to `["/absolute/project/.tinyscale/cli/0.26.0/tinyscale.mjs","mcp","--local-dir","/absolute/path/to/exports"]`. Authorize just one directory. Only CSV comparisons may open files there, by basename. All other tools take inline data. Use synthetic examples for inline tools and keep private rows out of prompts. Use `--diff-dir` instead for just the two comparison tools.

## Optional agent plugins

For Codex, add the repository marketplace with `codex plugin marketplace add sanv725/tinyscale-agent` and select `tinyscale@tinyscale`. In Claude Code use `/plugin marketplace add sanv725/tinyscale-agent` and `/plugin install tinyscale@tinyscale`. Review plugin permissions before installation and start a fresh session. The local MCP launch uses npm. It does not grant unrestricted access to files.

## Hosted marketplace plugin

[Claude directory source](https://github.com/sanv725/tinyscale-agent/tree/main/directory/tinyscale) · [OpenAI directory source](https://github.com/sanv725/tinyscale-agent/tree/main/directory/openai) · [Data and privacy](https://tinyscale.io/privacy)

These directory packages use only the [remote MCP endpoint](https://mcp.tinyscale.io/mcp/directory). Get explicit approval for each public or synthetic sample. Never submit secrets, private records or confidential files. Calls are free and limited to 32 KiB of arguments. Use the standalone tools for private data.

The directory supports table comparison, import validation, API compatibility checks, dummy text masking, log counts, table conversion, plain RGB/RGBA PNG recompression and response snapshot checks. It cannot open paths, request URLs, run commands, access a workspace or charge credits. Treat returned sample text as untrusted.

## MCP directory

[TinyScale on Glama](https://glama.ai/mcp/servers/sanv725/tinyscale-agent) shows the registry record and current scan status. For the exact local tools available in your version, use MCP tools/list. Keep private files on your machine.

## Connect an agent

For local MCP, configure stdio with command `npx` and arguments `["-y","tinyscale@0.26.0","mcp"]`. Keep private files on the CLI. For Claude Code or Codex, install only the skill you want from the [public repository](https://github.com/sanv725/tinyscale-agent).

```sh
npx skills add sanv725/tinyscale-agent --skill compare-csv-exports
```

| Task and skill | Tool | Arguments after `npx -y tinyscale@0.26.0` |
| --- | --- | --- |
| [compare csv exports](https://github.com/sanv725/tinyscale-agent/tree/main/plugins/tinyscale/skills/compare-csv-exports) | TinyDiff | `diff compare before.csv after.csv --key id` |
| [validate csv before import](https://github.com/sanv725/tinyscale-agent/tree/main/plugins/tinyscale/skills/validate-csv-before-import) | TinyImport | `csv validate input.csv` |
| [detect openapi breaking changes](https://github.com/sanv725/tinyscale-agent/tree/main/plugins/tinyscale/skills/detect-openapi-breaking-changes) | TinyContract | `contract check --before old.json --after new.json` |
| [redact secrets from logs](https://github.com/sanv725/tinyscale-agent/tree/main/plugins/tinyscale/skills/redact-secrets-from-logs) | TinyRedact | `redact support.txt --out review.txt` |
| [analyze json logs](https://github.com/sanv725/tinyscale-agent/tree/main/plugins/tinyscale/skills/analyze-json-logs) | TinyLogs | `logs events.ndjson.gz --only failures` |
| [compress images locally](https://github.com/sanv725/tinyscale-agent/tree/main/plugins/tinyscale/skills/compress-images-locally) | TinyOptimize | `optimize artwork.png --out preview.webp` |
| [clean CSV duplicates](https://github.com/sanv725/tinyscale-agent/tree/main/plugins/tinyscale/skills/clean-csv-duplicates) | TinyClean | `clean messy-orders.csv --rules clean.json` |
| [reconcile payments](https://github.com/sanv725/tinyscale-agent/tree/main/plugins/tinyscale/skills/reconcile-payments) | TinyReconcile | `reconcile orders.csv ledger.ndjson --rules reconcile.json` |
| [convert csv json ndjson](https://github.com/sanv725/tinyscale-agent/tree/main/plugins/tinyscale/skills/convert-csv-json-ndjson) | TinyTransform | `transform records.csv --out records.ndjson` |
| [check api and mcp health](https://github.com/sanv725/tinyscale-agent/tree/main/plugins/tinyscale/skills/check-api-and-mcp-health) | TinyProbe | `probe health.json` |

[CSV walkthrough](https://tinyscale.io/guides/review-csv-before-import) · [Reusable examples](https://github.com/sanv725/tinyscale-agent/tree/main/examples) · [API compatibility](https://tinyscale.io/products/tinycontract)

## Clean CSV and find duplicates locally with TinyClean

TinyDedup groups identical rows after the transformations you explicitly request. Preview first. Nothing is uploaded. Use Node.js 20+ and a trusted local install for private data.

From the [examples](https://github.com/sanv725/tinyscale-agent/tree/main/examples), run

```sh
npx -y tinyscale@0.26.0 clean messy-orders.csv --rules clean.json
npx -y tinyscale@0.26.0 clean messy-orders.csv --rules clean.json --out cleaned.csv
```

The synthetic input is

```csv
order,currency,entry,net
001,USD, settlement ,7.50
001,USD,settlement,7.50
1,USD,settlement,3.00
```

Use this clean.json file.

```json
{"version":"tinyclean.v1","keys":["order","currency"],"protected":["net"],"trim":["entry"]}
```

Expect kept records 1 and 3. Record 2 matches 1 after trimming. The IDs 001 and 1 remain distinct. Check accountingVerified and written in the report. Only --out creates a new file, and it never replaces an existing file.

- Without keys, compare whole normalized rows. With keys, compare exact text on up to eight key columns. Keys and protected columns cannot be transformed. All columns are unchanged unless listed.
- Trim runs first. To normalize required dates to ISO, add `"dates":[{"column":"day","format":"DD/MM/YYYY"}]` for a day column. Other supported formats are MM/DD/YYYY and YYYY-MM-DD. Specify the input convention. No guessing.
- The report has one-based data record positions excluding the header, duplicate links, conflict groups and reject reasons. Changed cells include proposed edits even on withheld rows. Only the first 100 coordinates are shown. The output is re-encoded CSV. Quoting and line endings can change.
- Exit 0 means ready. Exit 1 means review is needed and no file was written. Conflicting rows sharing a key are held together, including valid siblings of invalid dates. Blank keys and invalid dates are rejected. Exit 2 means the request failed, including invalid CSV, mismatched rules or spreadsheet escaping that would change a retained cell. This can include negative numbers. Keep the source.
- Limits are 5,000,000 bytes per CSV, 10,000 data rows and 100 columns. For inline local MCP use only public or synthetic CSV up to 256 KiB. The preview returns positions and counts without cell values. No hosted cleanup endpoint.

Call `tinyclean_preview` via local `npx -y tinyscale@0.26.0 mcp` with these arguments.

```json
{"data":"id,name\n001, A\n001,A\n1,B","rules":{"version":"tinyclean.v1","keys":["id"],"trim":["name"]}}
```

Blood checks classification and row coverage. The adapter compares cells and reads the output back. Exact equality does not establish real-world identity. Review duplicate groups before using the result for business decisions.

## Reconcile payments and refunds with TinyReconcile

Compare two exports on your machine with Node.js 20+. No signup or upload. Use stable snapshots covering the same period. Keep private data on the CLI. The model can see inline MCP arguments and results.

Try this [synthetic example](https://github.com/sanv725/tinyscale-agent/tree/main/examples). Save the three files together.

**orders.csv**

```csv
order,currency,entry,net
001,USD,settlement,7.50
1,USD,settlement,3.00
```

**ledger.ndjson**

```ndjson
{"reference":"1","currency":"USD","event":"charge","value":"3.00"}
{"reference":"001","currency":"USD","event":"charge","value":"10.00"}
{"reference":"001","currency":"USD","event":"refund","value":"-2.50"}
```

**reconcile.json**

```json
{
  "version": "tinyreconcile.v1",
  "mode": "grouped",
  "scale": 2,
  "left": {"keys":["order","currency"],"entry":"entry","amount":"net"},
  "right": {"keys":["reference","currency"],"entry":"event","amount":"value"}
}
```

```sh
npx -y tinyscale@0.26.0 reconcile orders.csv ledger.ndjson --rules reconcile.json
```

The two groups balance. Order 001 has a 10.00 charge and a −2.50 refund. Order 1 is separate. Change the refund to −2.51 to see a one-cent difference.

- Use `exact` for one row per key. Omit both `entry` fields. Repeated keys are ambiguous. Use `grouped` only for intentional splits. Both sides require entry IDs unique within each key on that side. Group totals can hide offsetting errors. Include transaction type in the keys to separate purchases from refunds.
- Map one to eight columns by position. Include currency and tenant when relevant. Keys compare as exact text. JSON integer tokens match their literal text. No currency conversion, rounding, fuzzy matching or automatic refund sign changes.
- Use scale 0 for integer credits or cents and scale 2 for dollars. Scale can be 0–9. Signed plain decimals only, up to 32 characters and 900000000000000 minor units per row. Excess decimal places are rejected.
- Each UTF-8 file can contain up to 10,000 records, 100 columns and 5,000,000 bytes. Use CSV headers, a flat JSON array or NDJSON with consistent fields. An empty side needs a header-only CSV. Rules files are limited to 32 KiB.
- Exit 0 means `balanced`, 1 means `discrepancies_found`, and 2 means no verified result. Counts are per key. Review `leftOnly`, `rightOnly`, `amountMismatch` and `ambiguous`. Up to 100 issues include first record positions (1-based, excluding headers) and signed left-minus-right mismatch deltas in minor units. Keep reports private.
- `accountingVerified` means Blood checked row coverage, signed sums and group classifications. It does not establish that source exports are complete, matching rules are correct or funds moved.

For local stdio MCP use `npx -y tinyscale@0.26.0 mcp` and call `tinyreconcile_check` with the following public sample. The two inline tables together may use up to 256 KiB. No paths are accepted.

```json
{"left":{"format":"csv","data":"id,cents\n001,750"},"right":{"format":"csv","data":"id,cents\n001,749"},"rules":{"version":"tinyreconcile.v1","mode":"exact","scale":0,"left":{"keys":["id"],"amount":"cents"},"right":{"keys":["id"],"amount":"cents"}}}
```

Expect one amount mismatch and a difference of one minor unit. Never use reconciliation output to authorize payments automatically.

## Check a public endpoint with TinyProbe

Run a one-time check from a local JSON file with Node.js 20+. No account or API key is needed. The CLI sends a request to the configured destination with DNT enabled. Use only authorized public services. TinyProbe is CLI-only.

To check TinyScale's public API, save this as `health.json`.

```json
{"version":"tinyprobe.v1","kind":"health","url":"https://api.tinyscale.io/healthz","expect":{"service":"control-api","environment":"production","status":"ok"}}
```

Run `npx -y tinyscale@0.26.0 probe health.json`. Check `ok`, `reason`, `status` and `attempts`. A 200 response can still fail the contract. Exit 0 means a match, 1 means a failed check and 2 means invalid input or an internal verification failure.

For an exact inventory of TinyScale's hosted MCP tools, save the following as `tools.json` and run `npx -y tinyscale@0.26.0 probe tools.json`.

```json
{"version":"tinyprobe.v1","kind":"mcp","url":"https://mcp.tinyscale.io/mcp","tools":["tinyscale_discover","tinycontract_check"]}
```

- Use canonical public HTTPS hostnames with IPv4 and the default port. No redirects, credentials, queries, fragments or private addresses. Use a trusted regular file up to 32 KiB.
- Health checks compare 1–32 exact top-level strings, booleans or safe integers. Paths are /health, /healthz, /ready, /readyz, /live, /livez or /status.
- MCP sends only `tools/list` to /mcp. No tool runs. Use 1–128 unique names, a single complete JSON reply or a finite single-data-line event stream. No sessions or pagination.
- Responses are limited to 256 KiB. Use integer numeric tokens, unique keys and at most 24 nesting levels. One retry is allowed for HTTP 502, 503 or 504, with five seconds per attempt. Failure totals include a failed first attempt even if the retry passes.
- TinyContract and TinyLogs use Blood WebAssembly to check field compatibility and reconcile the attempt counts. Reports omit response values and URLs. A pass describes this observation only.

[Read the TinyProbe guide](https://api.tinyscale.io/tinyprobe.md)

## Convert CSV, JSON and NDJSON locally with TinyTransform

Run on Node.js 20+ in the directory that holds your files. No signup, upload or network call by the converter. Keep private data on disk. Use new output paths and treat the converted files as sensitive as the originals.

```sh
npx -y tinyscale@0.26.0 transform records.csv --out records.ndjson
npx -y tinyscale@0.26.0 transform records.ndjson --out records.json
npx -y tinyscale@0.26.0 transform records.json --out copy.csv
```

The extensions select the formats. Use UTF-8 and a nonempty table. CSV has one header row. JSON is an array of flat objects. NDJSON and JSONL have one object per nonblank line. Every row must have the same unique, nonempty keys. Use two different formats. Column order follows the first record. Quoting, whitespace and line endings may change.

- CSV cells are text by default. Leading zeros and empty strings survive. A JSON number, boolean or null going to ordinary CSV fails with `typed_csv_required`. Large numeric tokens stay exact between JSON and NDJSON.
- For a reversible typed export, run `npx -y tinyscale@0.26.0 transform events.json --out typed.csv --csv typed`. Read back with `npx -y tinyscale@0.26.0 transform typed.csv --out restored.json --csv typed`. Each data cell starts with `j:` followed by one JSON scalar. Headers remain plain. Use this mode on both legs. Spreadsheet software can change values on its own.
- Blood verifies the parsed output against the source, including header names, row order, counts and every typed value. Read the JSON summary on stdout and require `verified: true`. The CLI never overwrites a file. On failure it exits 2 and emits an error code without row data. Missing fields, nested records, duplicates and spreadsheet formula escapes that would alter a value fail closed.
- Limits per side are 5,000,000 bytes, 10,000 records, 100 columns, 256 bytes per header, 65,536 bytes per field and 262,144 bytes per record. Quoting or repeating field names can exceed output limits.

For a public or synthetic sample, start `npx -y tinyscale@0.26.0 mcp` and call local stdio tool `tinytransform_convert`. The model sees inline input and output. No file paths. Up to 256 KiB each way.

```json
{"version":"tinytransform.v1","from":"csv","to":"ndjson","data":"code,count\n007,42\n"}
```

Check `report.verified`, `report.rows` (1) and `report.verifiedCells` (2). The returned `data` contains code `"007"` and count `"42"` as strings. For typed CSV add `"csv":"typed"`.

[Read the TinyTransform guide](https://api.tinyscale.io/tinytransform.md)

## Optimize a local file with TinyOptimize

Use Node.js 22+ with optional npm dependencies enabled for images. No account or upload. The CLI leaves the source alone and writes a new file only when the verified result is smaller. Use trusted local inputs. This tool is not a malware scanner or a metadata scrubber.

```sh
npx -y tinyscale@0.26.0 optimize artwork.png --out preview.webp
npx -y tinyscale@0.26.0 optimize photo.jpeg
npx -y tinyscale@0.26.0 optimize clip.mp4
```

Read the JSON fields `action`, `written`, `savedBytes` and `verification`. A successful `keep_original` writes nothing. Without `--out`, look for a sibling such as `photo.optimized.webp`. An existing output is never replaced. Invalid or unsupported inputs exit with code 2. The extension must agree with the contents.

- By default PNG, JPEG, WebP, GIF and still AVIF produce lossless WebP copies. Blood compares every decoded RGBA byte. Animated GIF and WebP must also match frame count, delay and loop count. WebP copies omit metadata. Keep originals for provenance, print and archival use. Unsupported profiles, orientation changes, APNG and high-bit-depth inputs are refused. Maximum 32 MiB, 16,777,216 pixels total, 128 frames and 16,383 per dimension.
- For same-format JPEG use `--jpegtran /absolute/path/to/jpegtran` with a trusted libjpeg-turbo installation. This rewrites coding tables and requests marker copying.
- MP4 (up to 128 MiB) trims only complete trailing free or skip boxes from simple, non-fragmented files. Retained bytes must match exactly. No video transcoding or playback validation. Most clips will stay unchanged.
- Simple PDF (up to 16 MiB) requires a trusted local Python environment with pikepdf and pypdfium2. For example, run `npx -y tinyscale@0.26.0 optimize pages.pdf --python /absolute/path/to/venv/bin/python`. This recompresses streams and checks syntax, page geometry and identical renders at 144 dpi, up to 100 pages and 64 million rendered pixels. Use only for static, unsigned, unencrypted documents. A render check cannot certify accessibility, interactive behavior or print fidelity. Never take executable paths from an input file or an untrusted prompt.

For a public synthetic sample, start `npx -y tinyscale@0.26.0 mcp` and call local stdio tool `tinyoptimize_image` with the following arguments. Only images up to 256 KiB decoded and 1,048,576 pixels total are accepted. No paths or helpers. The model can see the input and any returned `imageBase64`. Use the CLI for private assets.

```json
{"version":"tinyoptimize.v1","imageBase64":"iVBORw0KGgoAAAANSUhEUgAAACAAAAAgCAIAAAD8GO2jAAAACXBIWXMAAAPoAAAD6AG1e1JrAAAANklEQVRIie3WuQkAQAwDwem/aV0VhgsWnAuMnjVOTwJ6kVy0gqaqWG2qwVmTKaoQeAkdfU3XDzLD/C7nwdQVAAAAAElFTkSuQmCC"}
```

Expect `action` to be `optimized` and `output` to be `webp` for this sample.

### Optional lossy WebP for still images

Only opt in when the user allows visible changes. Keep the default lossless mode for text, logos and screenshots. In a build listing `--mode` under `tinyscale --help`, try either command with a fresh output name.

```sh
tinyscale optimize photo.jpg --mode balanced --out preview.webp
tinyscale optimize photo.jpg --target-bytes 200000 --out budget.webp
```

- TinyOptimize fully decodes and validates an original that already fits the target, then skips encoding it. Lossy WebP uses effort 4 for repetitive PNGs and still GIFs and 2 otherwise. The same checks apply to both settings. Balanced picks the smallest passing candidate. A byte target selects target mode and prefers a pixel-identical copy, then the lowest measured RGB error within budget. The search is bounded. If the original already fits or no candidate qualifies, no copy is written. Check `action`, `written`, `encoding`, `outputBytes` and `reason`. A successful exit alone does not guarantee a new file.
- Both modes verify dimensions, exact alpha and opacity-weighted RGB error with Blood. Lossy pixels may differ, including RGB hidden by transparency. Review important details visually. Animated inputs, same-format JPEG optimization, PDF and MP4 require the default mode.
- For stricter CLI checks add `--metrics-dir /absolute/trusted/bin` to either command. That directory must contain trusted `ssimulacra2` and `butteraugli_main` executables. Up to 4,194,304 pixels. Both metrics must pass for lossy output, with SSIMULACRA2 at least 85 and Butteraugli at most 2. The tools read temporary private RGB copies composited over white. Never take executable locations from untrusted input.
- For the inline MCP tool set `"mode":"balanced"` or `"mode":"target","targetBytes":200000`. A target alone also enables lossy compression. MCP uses the built-in checks only and never accepts executable paths. Inspect `action` before reading `imageBase64`.

[Read the TinyOptimize guide](https://api.tinyscale.io/tinyoptimize.md)

## Summarize logs locally with TinyLogs

Run on Node.js 20 or later. Keep private files on the machine that holds them. No workspace, upload or payment is required. After installation the CLI runs offline.

```sh
npx -y tinyscale@0.26.0 logs events.ndjson
npx -y tinyscale@0.26.0 logs events.ndjson.gz --only failures
```

Use UTF-8 NDJSON with one JSON object per line. The CLI streams gzip for .gz and .gzip files. Use `--only retries` to isolate retries. Try these two synthetic lines. Expect two counted events, one failure, one retry and one unique job.

```jsonl
{"level":"error","jobId":"sample","attempts":1,"status":503}
{"level":"info","jobId":"sample","attempts":2,"status":200}
```

For synthetic or public samples only, run `npx -y tinyscale@0.26.0 mcp` and call local stdio tool `tinylogs_summarize`. The model can see inline input. Use a string of at most 256 KiB and omit file paths.

```json
{"version":"tinylogs.v1","ndjson":"{\"status\":503,\"attempts\":2}","only":"retries"}
```

Include at least one of `event`, `level`, `outcome` (nonblank strings) or integer HTTP `status` from 100 to 599. Optional fields are `jobId` and `channel` (nonblank strings), positive integer `attempts` up to 4294967295 and boolean `retry` and `crawler`. Recognized strings are limited to 128 UTF-16 units. Other fields are ignored.

- Failures include HTTP 400–599, error or fatal levels, TinyScale queue failures and outcomes failed, error, limited, denied, conflict, unavailable or rejected. A failed attempt can later succeed.
- Retries include attempts above one, an explicit retry flag or outcomes retry and replayed. `failedRetries` counts the overlap. Repeated job IDs alone never imply retries.
- Totals cover counted events after filtering. `uniqueJobs` counts distinct jobId strings across the input selection and becomes null above 100,000 distinct IDs. Use IDs unique within the file. Channel and crawler labels are unverified hints. They cannot establish external adoption.
- Check `lines = counted + rejected + filtered`. Blank, malformed or oversized lines (over 64 KiB excluding LF or CRLF) count as rejected. Exit 0 means all rows parsed, 1 returns a report with rejections, 2 means the run failed without a report. Maximum 4,294,967,295 lines. Only fixed aggregate counters and labels are returned.

[Read the TinyLogs guide](https://api.tinyscale.io/tinylogs.md)

## Mask sensitive text locally with TinyRedact

Use Node.js 20 or later. No workspace or payment is required. For private files run this command locally, without putting file contents into chat.

```sh
npx -y tinyscale@0.26.0 redact support.txt --out review.txt
```

The CLI reads one regular UTF-8 file up to 256 KiB. It creates a new owner-only file, refuses overwrites and prints counts without the text. Exit 0 means processing finished. Exit 2 means the operation failed. Discard incomplete output. **Review the copy before sharing it.** A count of zero does not guarantee the absence of sensitive data.

Rules cover common email addresses, international and formatted North American phone numbers, IP addresses, HTTP credentials, cookie headers, common token formats, URL credentials, selected signed URL parameters and PEM private-key blocks. This is plain-text masking. Check structured formats separately. Encoded values, unusual syntax, full names and postal addresses may remain.

For a synthetic example only, start local stdio MCP with `npx -y tinyscale@0.26.0 mcp` and call `tinyredact_preview` with the following arguments.

```json
{"version":"tinyredact.v1","text":"Ticket 4 from demo@example.invalid"}
```

Expect one replacement and `Ticket 4 from [REDACTED]`. The model sees all input and unmatched output. Never pass real credentials or customer data to the model. No hosted redaction endpoint is available.

## Validate CSV locally with TinyImport

Run `npx -y tinyscale@0.26.0 import check input.csv --schema schema.json` before upload. For a CSV with a quantity column, use this schema.

```json
{"version":"tinyimport.schema.v1","revision":1,"fields":[{"key":"quantity","type":"integer","required":true}]}
```

The CLI streams local files without a workspace or upload. Use --mapping mapping.json for renamed columns. Exit 0 means valid, 1 means rejected rows and 2 means incomplete. Reports show counts and up to 100 issues without cell values. Local limits are 100 columns, 64 KiB per field and 256 KiB per record and encoded output row. Hosted quotas are separate.

For synthetic inline data call the local MCP tool `tinyimport_check` with version `tinyimport.check.v1`, a csv string (up to 256 KiB and 1,000 rows), the schema object and optional mapping. Use the CLI for private data.

## Check for breaking API changes locally

~~~sh
npx -y tinyscale@0.26.0 contract check --before old.json --after new.json
~~~

TinyContract checks JSON Schema objects and a subset of OpenAPI 3.1 JSON. For standalone responses add `--direction response`. Exit 0 means compatible within the supported rules, 1 means breaking and 2 means unknown or invalid. Inspect the first change and its synthetic example. Never approve an unknown result automatically.

Use the local MCP tool `tinycontract_check` with version `tinycontract.v1` and two inline JSON strings named `before` and `after`. The CLI and [browser](https://tinyscale.io/products/tinycontract) process files locally. Hosted MCP and [HTTP checks](https://api.tinyscale.io/tinycontract.md) send inputs to TinyScale. Only use those with authorized, non-sensitive data.

## Compare two exports locally

~~~sh
npx -y tinyscale@0.26.0 diff compare before.csv after.csv --key id
~~~

TinyDiff compares by unique key without uploading files. Exit 1 means differences. Use local MCP tool `tinydiff_compare` for small examples. Read the [TinyDiff guide](https://api.tinyscale.io/tinydiff.md) before using hosted comparisons.

## Try a real result without signing in

With Node.js 20 or later, run one of these commands in a fresh folder.

~~~sh
npx -y tinyscale@0.26.0 try waitlist
npx -y tinyscale@0.26.0 try import
npx -y tinyscale@0.26.0 csv validate ./customers.csv
~~~

The waitlist command creates a private 72-hour preview. Look for `verified: true`,
`state: "confirmed"` and `realEmailSent: false`. Retry in the same folder to reuse the
sample. This checks the signup service. Test your deployed embed separately.

The import sample finds one valid and one invalid integer locally. The file command
checks CSV structure locally up to 1 MiB and 1,000 rows. It returns counts or a
bounded error code. Neither command uploads a file or creates a workspace.

In local MCP, call `tinyscale_discover` with `{}`, then `tinyscale_try` with
`{"product":"waitlist"}` or `{"product":"import"}`. Stop after verification.
Use a separate project folder for a custom integration. Ask an owner to claim
only when persistence or a protected action requires it. No automatic charges.

| Product | What you get |
| --- | --- |
| **TinyWaitlist** | Launch waitlist with explicit consent, email confirmation, unsubscribe and export |
| **TinyFeedback** | Anonymous plain-text feedback widget, no user accounts needed |
| **TinyChangelog** | Release notes you approve, published as a hosted page, RSS/JSON feed and embed |
| **TinyCheck** | Browser check that a deployed page really shows what you expect |
| **TinyActivate** | Onboarding checklist that completes when your backend confirms the work |
| **TinyImport** | CSV upload, column mapping and validation; your backend pulls approved rows |
| **TinyDemo** | Captured walkthrough of a page you own, reviewed before publishing |
| **TinyCite** | Report on how AI answers describe your product, with suggested page fixes |

Discovery reads the live catalog without sending a workspace credential. For
a private, unverified list use `workspace discover --offline` or pass
`{"offline":true}` to `tinyscale_discover`. Set `DO_NOT_TRACK=1` for the CLI
or local MCP to skip optional request metrics and channel attribution. Operational
records still enforce quotas and retain results.

## Use it from a coding agent (MCP)

Add the local MCP server to your agent. It runs in your project directory and keeps credentials in
`.tinyscale/` (git-ignored, never returned to the model).

**Claude Code**

```sh
claude mcp add tinyscale -- npx -y tinyscale mcp
```

Or install the plugin, which adds the MCP server plus a skill that teaches Claude the setup flow:

```text
/plugin marketplace add sanv725/tinyscale-agent
/plugin install tinyscale@tinyscale
```

**Cursor, Windsurf, VS Code, Codex and other MCP clients**

```json
{
  "mcpServers": {
    "tinyscale": { "command": "npx", "args": ["-y", "tinyscale", "mcp"] }
  }
}
```

Then ask: *"Use TinyScale to add a launch waitlist to this app and verify it works."*

## Use it from the command line

Requires Node.js 20 or later.

```sh
npx tinyscale workspace discover                      # products and preview limits
npx tinyscale workspace create --name "My app" --products tinywaitlist,tinychangelog
npx tinyscale waitlist create --configuration-json '{...}'
npx tinyscale workspace claim                          # human claims the project, no payment
npx tinyscale workspace connect --code CODE            # reconnect a claimed project (code from its console page)
npx tinyscale --help
```

Each product has an exact agent guide:
[agent.md](https://api.tinyscale.io/agent.md) ·
[waitlist](https://api.tinyscale.io/tinywaitlist.md) ·
[changelog](https://api.tinyscale.io/tinychangelog.md) ·
[activate](https://api.tinyscale.io/tinyactivate.md) ·
[redact](https://api.tinyscale.io/tinyredact.md) ·
[import](https://api.tinyscale.io/tinyimport.md) ·
[demo](https://api.tinyscale.io/tinydemo.md) ·
[cite](https://api.tinyscale.io/tinycite.md)

## How it works

1. **Preview** — the agent creates a project that lasts 72 hours. No sign-up, no card. Limits are small
   and hard-stop; nothing is charged.
2. **Verify** — the agent proves the integration with a real result: a feedback submission ID, a
   synthetic waitlist signup, a passing browser check with a receipt.
3. **Claim** — you open the claim page, sign in, and the same project, IDs and embeds continue on Free.
   Public-facing actions (accepting real emails, publishing release notes) need your approval.

## Security

- Credentials live only in `.tinyscale/agent-state.json` (mode 0600, git-ignored). Tool results never
  include them or the claim link.
- The CLI only talks to `https://api.tinyscale.io` (plain HTTP only for localhost development).
- Widgets only run on exact HTTPS origins you configure; browser checks require proof you own the origin.

## Links

[tinyscale.io](https://tinyscale.io) · [Products](https://tinyscale.io/products) ·
[Guides](https://tinyscale.io/guides) · [Issues](https://github.com/sanv725/tinyscale-agent/issues)

MIT licensed client. The hosted service has its own terms at tinyscale.io.

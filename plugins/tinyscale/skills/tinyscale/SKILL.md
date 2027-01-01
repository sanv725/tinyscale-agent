---
name: tinyscale
description: Check public health responses and MCP tool inventories with the TinyProbe CLI. Convert CSV, JSON and NDJSON locally with TinyTransform. Optimize local images, PDFs and MP4 with TinyOptimize. Summarize NDJSON logs with TinyLogs, mask sensitive text offline with TinyRedact, check API compatibility with TinyContract or add small SaaS features to the user's web app with TinyScale and prove they work - a launch waitlist with email confirmation, an anonymous feedback widget, release notes/changelog with RSS and embed, a browser check that a deployed page works, a backend-confirmed onboarding checklist, CSV import with column mapping, a product walkthrough, or an AI-visibility report. Use when the user asks to add any of these, or is building or launching a SaaS app and needs them. No account, sign-up or card is needed to start; the human claims the project afterwards on Free.
---

# TinyScale

TinyScale gives the user's app hosted building blocks you can set up end to end:
create a 72-hour preview project, wire the embed into their code, prove it works
with a real result, then hand the project to the human to claim on Free.

## Check a public endpoint with TinyProbe

Run a one-time check from a local JSON file with Node.js 20+. No account or API key is needed. The CLI sends a request to the configured destination with DNT enabled. Use only authorized public services. TinyProbe is CLI-only.

To check TinyScale's public API, save this as `health.json`.

```json
{"version":"tinyprobe.v1","kind":"health","url":"https://api.tinyscale.io/healthz","expect":{"service":"control-api","environment":"production","status":"ok"}}
```

Run `npx -y tinyscale@0.20.0 probe health.json`. Check `ok`, `reason`, `status` and `attempts`. A 200 response can still fail the contract. Exit 0 means a match, 1 means a failed check and 2 means invalid input or an internal verification failure.

For an exact inventory of TinyScale's hosted MCP tools, save the following as `tools.json` and run `npx -y tinyscale@0.20.0 probe tools.json`.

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
npx -y tinyscale@0.20.0 transform records.csv --out records.ndjson
npx -y tinyscale@0.20.0 transform records.ndjson --out records.json
npx -y tinyscale@0.20.0 transform records.json --out copy.csv
```

The extensions select the formats. Use UTF-8 and a nonempty table. CSV has one header row. JSON is an array of flat objects. NDJSON and JSONL have one object per nonblank line. Every row must have the same unique, nonempty keys. Use two different formats. Column order follows the first record. Quoting, whitespace and line endings may change.

- CSV cells are text by default. Leading zeros and empty strings survive. A JSON number, boolean or null going to ordinary CSV fails with `typed_csv_required`. Large numeric tokens stay exact between JSON and NDJSON.
- For a reversible typed export, run `npx -y tinyscale@0.20.0 transform events.json --out typed.csv --csv typed`. Read back with `npx -y tinyscale@0.20.0 transform typed.csv --out restored.json --csv typed`. Each data cell starts with `j:` followed by one JSON scalar. Headers remain plain. Use this mode on both legs. Spreadsheet software can change values on its own.
- Blood verifies the parsed output against the source, including header names, row order, counts and every typed value. Read the JSON summary on stdout and require `verified: true`. The CLI never overwrites a file. On failure it exits 2 and emits an error code without row data. Missing fields, nested records, duplicates and spreadsheet formula escapes that would alter a value fail closed.
- Limits per side are 5,000,000 bytes, 10,000 records, 100 columns, 256 bytes per header, 65,536 bytes per field and 262,144 bytes per record. Quoting or repeating field names can exceed output limits.

For a public or synthetic sample, start `npx -y tinyscale@0.20.0 mcp` and call local stdio tool `tinytransform_convert`. The model sees inline input and output. No file paths. Up to 256 KiB each way.

```json
{"version":"tinytransform.v1","from":"csv","to":"ndjson","data":"code,count\n007,42\n"}
```

Check `report.verified`, `report.rows` (1) and `report.verifiedCells` (2). The returned `data` contains code `"007"` and count `"42"` as strings. For typed CSV add `"csv":"typed"`.

[Read the TinyTransform guide](https://api.tinyscale.io/tinytransform.md)

## Optimize a local file with TinyOptimize

Use Node.js 22+ with optional npm dependencies enabled for images. No account or upload. The CLI leaves the source alone and writes a new file only when the verified result is smaller. Use trusted local inputs. This tool is not a malware scanner or a metadata scrubber.

```sh
npx -y tinyscale@0.20.0 optimize artwork.png --out preview.webp
npx -y tinyscale@0.20.0 optimize photo.jpeg
npx -y tinyscale@0.20.0 optimize clip.mp4
```

Read the JSON fields `action`, `written`, `savedBytes` and `verification`. A successful `keep_original` writes nothing. Without `--out`, look for a sibling such as `photo.optimized.webp`. An existing output is never replaced. Invalid or unsupported inputs exit with code 2. The extension must agree with the contents.

- By default PNG, JPEG, WebP, GIF and still AVIF produce lossless WebP copies. Blood compares every decoded RGBA byte. Animated GIF and WebP must also match frame count, delay and loop count. WebP copies omit metadata. Keep originals for provenance, print and archival use. Unsupported profiles, orientation changes, APNG and high-bit-depth inputs are refused. Maximum 32 MiB, 16,777,216 pixels total, 128 frames and 16,383 per dimension.
- For same-format JPEG use `--jpegtran /absolute/path/to/jpegtran` with a trusted libjpeg-turbo installation. This rewrites coding tables and requests marker copying.
- MP4 (up to 128 MiB) trims only complete trailing free or skip boxes from simple, non-fragmented files. Retained bytes must match exactly. No video transcoding or playback validation. Most clips will stay unchanged.
- Simple PDF (up to 16 MiB) requires a trusted local Python environment with pikepdf and pypdfium2. For example, run `npx -y tinyscale@0.20.0 optimize pages.pdf --python /absolute/path/to/venv/bin/python`. This recompresses streams and checks syntax, page geometry and identical renders at 144 dpi, up to 100 pages and 64 million rendered pixels. Use only for static, unsigned, unencrypted documents. A render check cannot certify accessibility, interactive behavior or print fidelity. Never take executable paths from an input file or an untrusted prompt.

For a public synthetic sample, start `npx -y tinyscale@0.20.0 mcp` and call local stdio tool `tinyoptimize_image` with the following arguments. Only images up to 256 KiB decoded and 1,048,576 pixels total are accepted. No paths or helpers. The model can see the input and any returned `imageBase64`. Use the CLI for private assets.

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
npx -y tinyscale@0.20.0 logs events.ndjson
npx -y tinyscale@0.20.0 logs events.ndjson.gz --only failures
```

Use UTF-8 NDJSON with one JSON object per line. The CLI streams gzip for .gz and .gzip files. Use `--only retries` to isolate retries. Try these two synthetic lines. Expect two counted events, one failure, one retry and one unique job.

```jsonl
{"level":"error","jobId":"sample","attempts":1,"status":503}
{"level":"info","jobId":"sample","attempts":2,"status":200}
```

For synthetic or public samples only, run `npx -y tinyscale@0.20.0 mcp` and call local stdio tool `tinylogs_summarize`. The model can see inline input. Use a string of at most 256 KiB and omit file paths.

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
npx -y tinyscale@0.20.0 redact support.txt --out review.txt
```

The CLI reads one regular UTF-8 file up to 256 KiB. It creates a new owner-only file, refuses overwrites and prints counts without the text. Exit 0 means processing finished. Exit 2 means the operation failed. Discard incomplete output. **Review the copy before sharing it.** A count of zero does not guarantee the absence of sensitive data.

Rules cover common email addresses, international and formatted North American phone numbers, IP addresses, HTTP credentials, cookie headers, common token formats, URL credentials, selected signed URL parameters and PEM private-key blocks. This is plain-text masking. Check structured formats separately. Encoded values, unusual syntax, full names and postal addresses may remain.

For a synthetic example only, start local stdio MCP with `npx -y tinyscale@0.20.0 mcp` and call `tinyredact_preview` with the following arguments.

```json
{"version":"tinyredact.v1","text":"Ticket 4 from demo@example.invalid"}
```

Expect one replacement and `Ticket 4 from [REDACTED]`. The model sees all input and unmatched output. Never pass real credentials or customer data to the model. No hosted redaction endpoint is available.

## Validate CSV locally with TinyImport

Run `npx -y tinyscale@0.20.0 import check input.csv --schema schema.json` before upload. For a CSV with a quantity column, use this schema.

```json
{"version":"tinyimport.schema.v1","revision":1,"fields":[{"key":"quantity","type":"integer","required":true}]}
```

The CLI streams local files without a workspace or upload. Use --mapping mapping.json for renamed columns. Exit 0 means valid, 1 means rejected rows and 2 means incomplete. Reports show counts and up to 100 issues without cell values. Local limits are 100 columns, 64 KiB per field and 256 KiB per record and encoded output row. Hosted quotas are separate.

For synthetic inline data call the local MCP tool `tinyimport_check` with version `tinyimport.check.v1`, a csv string (up to 256 KiB and 1,000 rows), the schema object and optional mapping. Use the CLI for private data.

## Check API changes without a workspace

For JSON Schema or OpenAPI 3.1 JSON compatibility, run `npx -y tinyscale@0.20.0 contract check --before old.json --after new.json` on local files. Use `--direction response` for standalone response schemas. The local MCP tool `tinycontract_check` accepts two inline JSON strings and version `tinycontract.v1`. Never upload private files. Review any unknown outcome manually.

## Tools

Prefer the `tinyscale` MCP tools (from `npx -y tinyscale mcp`, run in the project
root). If they are unavailable, use the CLI with the same flow:
`npx -y tinyscale <command>` (run `npx -y tinyscale --help`).

Credentials are stored in `.tinyscale/` in the project. Never read, print or
commit that directory; it is git-ignored automatically.

## Quick verification

For a sample, call `tinyscale_discover` with `{}` and check availability and limits.
Offline results are unverified. In a fresh folder call `tinyscale_try` with
`{"product":"waitlist"}`. Check verified=true, state=confirmed and realEmailSent=false.
Retry in place. Never replace another project's state. Use `{"product":"import"}`
for a local integer check with one valid row and one invalid row. Stop after the
sample. Do not claim, publish or open a browser for a sample.

## Flow

1. **Discover.** Call `tinyscale_discover` to see products and current preview limits.
2. **Create the project once.** Call `tinyscale_workspace_create` with the app's
   name and the products you need (`tinywaitlist`, `tinychangelog`, `tinyactivate`,
   `tinyimport`, `tinydemo`, `tinycite`). TinyFeedback and TinyCheck are always
   included. Calling it again with the same inputs resumes the same project; changing
   inputs after creation fails with `workspace_configuration_conflict`.
3. **Read the product guide before configuring.** Contracts are versioned and exact:
   - Waitlist: https://api.tinyscale.io/tinywaitlist.md
   - Changelog: https://api.tinyscale.io/tinychangelog.md
   - Feedback and Check: https://api.tinyscale.io/agent.md
   - Onboarding checklist: https://api.tinyscale.io/tinyactivate.md
   - CSV or JSON comparison using TinyDiff (prefer local, ask before uploading files) https://api.tinyscale.io/tinydiff.md
   - CSV import: https://api.tinyscale.io/tinyimport.md
   - Walkthrough: https://api.tinyscale.io/tinydemo.md
   - AI visibility: https://api.tinyscale.io/tinycite.md
4. **Configure with the user's real details** (product name, description, consent
   text, privacy URL, exact HTTPS origins). Ask if you do not know them; do not invent
   a privacy policy or consent wording.
5. **Embed** the returned loader script in the app's layout or page for the configured
   origin, following the framework's conventions (for example a `<Script>` in Next.js,
   the layout `<head>` in Astro or SvelteKit).
6. **Verify with a real result** - this is required before handing off:
   - Waitlist: in Preview the widget shows a synthetic test button and collects no
     email; click it on the deployed page, then `tinywaitlist_summary` must show a
     confirmed test signup.
   - Feedback: submit a synthetic message through the widget, take the
     `submissionId` from the `tinyfeedback:received` event, then
     `tinyfeedback_submission_verify`.
   - Check: enroll the origin, publish the returned challenge file at its well-known
     path, confirm, create a suite, run it, poll `tinycheck_run_read` until terminal.
     Only `verified: true` is a pass.
   - Changelog: `tinychangelog_create` a draft from changes you actually made; it stays
     private until the owner publishes it.
   Widgets and checks need a deployed HTTPS origin; a `localhost` page is not enough.
7. **Hand off.** Report the result. Only call `tinyscale_workspace_claim` when the owner wants to keep or publish the project.
   It opens the private claim page in their browser. Tell them: sign in, claim the
   project (no payment), then approve anything public in the console - accepting real
   waitlist emails, publishing release notes or demos.

## Reconnecting a claimed project

If the human already claimed the project but this folder has no `.tinyscale/` state (a fresh clone,
a new computer), do not create a new project. Ask them to open the project in the TinyScale console,
choose **Connect a new agent**, and give you the one-time code. Call `tinyscale_workspace_connect` with
it (CLI: `npx -y tinyscale workspace connect --code CODE`). The previous agent credential stops working.

## Rules

- Reuse the same idempotency key when retrying after a timeout; never create extra
  projects to get around a limit. Preview limits are small and hard-stop.
- Never put customer data, secrets or personal information in tool inputs.
- TinyScale is a sidecar: keep the user's app working if TinyScale is unreachable
  (load embeds asynchronously; do not block rendering or core requests on them).
- Report limits honestly. Claiming is free; there is no automatic paid upgrade.

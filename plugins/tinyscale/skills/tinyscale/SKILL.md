---
name: tinyscale
description: Mask sensitive text offline with TinyRedact, check API compatibility with TinyContract or add small SaaS features to the user's web app with TinyScale and prove they work - a launch waitlist with email confirmation, an anonymous feedback widget, release notes/changelog with RSS and embed, a browser check that a deployed page works, a backend-confirmed onboarding checklist, CSV import with column mapping, a product walkthrough, or an AI-visibility report. Use when the user asks to add any of these, or is building or launching a SaaS app and needs them. No account, sign-up or card is needed to start; the human claims the project afterwards on Free.
---

# TinyScale

TinyScale gives the user's app hosted building blocks you can set up end to end:
create a 72-hour preview project, wire the embed into their code, prove it works
with a real result, then hand the project to the human to claim on Free.

## Mask sensitive text locally with TinyRedact

Use Node.js 20 or later. No workspace or payment is required. For private files run this command locally, without putting file contents into chat.

```sh
npx -y tinyscale@0.15.0 redact support.txt --out review.txt
```

The CLI reads one regular UTF-8 file up to 256 KiB. It creates a new owner-only file, refuses overwrites and prints counts without the text. Exit 0 means processing finished. Exit 2 means the operation failed. Discard incomplete output. **Review the copy before sharing it.** A count of zero does not guarantee the absence of sensitive data.

Rules cover common email addresses, international and formatted North American phone numbers, IP addresses, HTTP credentials, cookie headers, common token formats, URL credentials, selected signed URL parameters and PEM private-key blocks. This is plain-text masking. Check structured formats separately. Encoded values, unusual syntax, full names and postal addresses may remain.

For a synthetic example only, start local stdio MCP with `npx -y tinyscale@0.15.0 mcp` and call `tinyredact_preview` with the following arguments.

```json
{"version":"tinyredact.v1","text":"Ticket 4 from demo@example.invalid"}
```

Expect one replacement and `Ticket 4 from [REDACTED]`. The model sees all input and unmatched output. Never pass real credentials or customer data to the model. No hosted redaction endpoint is available.

## Validate CSV locally with TinyImport

Run `npx -y tinyscale@0.15.0 import check input.csv --schema schema.json` before upload. For a CSV with a quantity column, use this schema.

```json
{"version":"tinyimport.schema.v1","revision":1,"fields":[{"key":"quantity","type":"integer","required":true}]}
```

The CLI streams local files without a workspace or upload. Use --mapping mapping.json for renamed columns. Exit 0 means valid, 1 means rejected rows and 2 means incomplete. Reports show counts and up to 100 issues without cell values. Local limits are 100 columns, 64 KiB per field and 256 KiB per record and encoded output row. Hosted quotas are separate.

For synthetic inline data call the local MCP tool `tinyimport_check` with version `tinyimport.check.v1`, a csv string (up to 256 KiB and 1,000 rows), the schema object and optional mapping. Use the CLI for private data.

## Check API changes without a workspace

For JSON Schema or OpenAPI 3.1 JSON compatibility, run `npx -y tinyscale@0.15.0 contract check --before old.json --after new.json` on local files. Use `--direction response` for standalone response schemas. The local MCP tool `tinycontract_check` accepts two inline JSON strings and version `tinycontract.v1`. Never upload private files. Review any unknown outcome manually.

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

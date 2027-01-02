# TinyScale for coding agents

Clean duplicate rows, reconcile payments, compare CSV exports by ID, check a schema change or inspect an import. The skills also cover log summaries, redaction, conversion, compression and public health checks. Use Node.js 20+ for local CLI commands. Only run a package when the project allows it. Keep private inputs on the machine.

In Claude Code, install from the public marketplace with `/plugin install tinyscale --marketplace sanv725/tinyscale-agent`.

Try the [example exports](https://github.com/sanv725/tinyscale-agent/tree/main/examples) from a trusted folder.

```sh
npx -y tinyscale@0.26.0 diff compare before.csv after.csv --key id
```

One added, one removed and one modified row produce differences_found and exit 1. If a connected MCP tool only takes inline data, use synthetic examples. File access requires explicit directory selection. Hosted projects and public checks make network requests. Never send private exports to them.

[Task guides](https://tinyscale.io/guides) · [Privacy](https://tinyscale.io/privacy) · [Issues](https://github.com/sanv725/tinyscale-agent/issues)

# Check exports and request contracts in GitHub Actions

Use a Linux runner with Node 22 and npm. Set read-only permissions. Replace RELEASE_SHA with the reviewed full commit of [tinyscale-agent](https://github.com/sanv725/tinyscale-agent/commits/main). Use the actions independently. No credentials, hosted tools or file uploads are needed. The first run downloads the pinned npm package with lifecycle scripts disabled.

```yaml
name: Data checks
on: [pull_request]
permissions:
  contents: read
jobs:
  check:
    runs-on: ubuntu-24.04
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1
        with:
          persist-credentials: false
      - uses: sanv725/tinyscale-agent/actions/csv-diff@RELEASE_SHA
        id: exports
        with:
          before: exports/before.csv
          after: exports/after.csv
          key: id
      - uses: sanv725/tinyscale-agent/actions/contract@RELEASE_SHA
        with:
          before: schemas/deployed.json
          after: schemas/proposed.json
```

The CSV action reports `added`, `removed`, `modified` and `unchanged` as outputs. Differences succeed so downstream steps can set a policy, such as stopping on removals. A breaking request change fails the contract action. Unknown results and invalid inputs fail both actions. Only counts and verdicts enter the log. Do not use pull_request_target with untrusted inputs.

For a local reconciliation script, from the root of a trusted checkout of this repository run

```sh
BEFORE=examples/before.csv AFTER=examples/after.csv CSV_KEY=id node actions/check.mjs csv
BEFORE=examples/old.json AFTER=examples/new.json node actions/check.mjs contract
```

The first example reports one addition, removal and modification. The second deliberately fails with a breaking verdict.

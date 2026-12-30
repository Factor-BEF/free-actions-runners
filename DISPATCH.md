# Dispatch template: shard batch work across up to 20 runners

Copy into a workflow file (web UI, local token lacks workflow scope), adapt the
run step. Keep macOS shards <= 5, total concurrent <= 20, each shard < 6 hours,
outputs via artifacts, no secrets in repo/inputs.

```yaml
name: batch
on:
  workflow_dispatch:
jobs:
  shard:
    strategy:
      fail-fast: false
      matrix:
        shard: [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19]
    runs-on: ubuntu-latest
    timeout-minutes: 350
    steps:
      - uses: actions/checkout@v4
      - name: Run shard
        run: python job.py --shard ${{ matrix.shard }} --of 20
      - uses: actions/upload-artifact@v4
        with:
          name: shard-${{ matrix.shard }}
          path: out/
```

For cross-platform builds use os matrix instead:
`os: [ubuntu-latest, windows-latest, macos-latest, macos-26-intel]`.

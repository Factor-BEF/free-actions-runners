# free-actions-runners

GitHub Actions standard runners on a public repo: free, unlimited minutes, no expiry, no card.
Account: Factor-BEF. Verified 2026-12-30 (runs #1 and #2, all jobs success).

## Machines (measured)
| Label | CPU | RAM | Notes |
|---|---|---|---|
| ubuntu-latest | 4 | ~15.6 GB | Linux x86_64 |
| windows-latest | 4 | ~16 GB | Windows 2025 |
| macos-latest | 3 (M1) | 7 GB | macOS arm64 |
| macos-26-intel | 4 (i7-8700B) | 15.0 GB | macOS x86_64, also macos-15-intel |
| ubuntu-24.04-arm / windows-11-arm | 4 | 16 GB | arm64 variants |
| ubuntu-slim | 1 | 5 GB | 15-min job cap |

## Dispatch rules (read before sending work here)
- Parallelism: Free plan max **20 concurrent jobs**, macOS max **5**. Extra jobs queue.
  Shard batch work with a matrix, e.g. 18x ubuntu + 2x macos, each shard independent.
- Each job max **6 hours**, machine is destroyed afterwards. No persistent disk,
  no inbound ports, no public IP. **Not a VPS.** Long-running servers / proxies /
  mining violate GitHub terms and risk the account. Only build/test/batch jobs
  whose output comes back as artifacts.
- Public repo = code is public. Never put secrets, private data, or tokens in
  this repo or in workflow inputs. Use artifacts for outputs (90-day retention).
- Trigger: Actions -> free-runners -> Run workflow, or `gh workflow run`.
  Local gh token has no `workflow` scope: edit workflow files in the web UI.
- Scheduled workflows in public repos auto-disable after 60 days of repo inactivity.

## Current workflow
`free-runners` (manual): matrix of the 4 machines above, prints spec, uploads
`spec-<os>` artifacts. Reuse as template: replace spec step with build/test/package
steps per OS, keep matrix sharding for batch work. See DISPATCH.md.

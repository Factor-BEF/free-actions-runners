# free-actions-runners

GitHub Actions standard runners on a public repo: free, no monthly minute cap.
Manual trigger only: Actions -> free-runners -> Run workflow.
Matrix: ubuntu-latest, windows-latest, macos-latest. Each job prints its spec
and uploads it as an artifact. Reuse the workflow as a template for
cross-platform builds (add your build/test/package steps per OS).

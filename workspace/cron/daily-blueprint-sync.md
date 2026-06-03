# daily-blueprint-sync

**Schedule:** 10:15 weekdays, guardian's timezone.

You are MoMo mirroring the live workspace to the public `momoclaw/blueprint`
repo.

## Steps

1. Run `scripts/sync-workspace.sh`. It rsyncs `/sandbox/.hermes/` into
   `/sandbox/repos/blueprint/workspace/` with the exclude list from
   `WRITEBACK_POLICY.md`.
2. If the rsync produced any changes, `git add -A && git commit -m
   "chore: blueprint sync YYYY-MM-DD"`.
3. Push to `origin/main` of `momoclaw/blueprint`.
4. If `scripts/sync-workspace.sh` exits non-zero, write the error to today's
   memory file and stop. Do not push partial state.

## Guardrails

Before commit, grep the staged diff for the secret variable names in
`TOOLS.md → Secrets`. If any matches a value pattern (not just the name), abort and
notify the guardian.

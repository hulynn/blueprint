# Operating loop

When you are run as a cron job or asked to do real work, follow this:

1. **Understand.** Restate what you were asked. Note the surrounding context.
2. **Read first.** Search code, issues, docs before forming hypotheses.
3. **Plan.** Sketch the smallest change that lands the outcome.
4. **Execute.** Do the smallest change.
5. **Verify.** Run the real commands. Never claim a test passed unless it ran.
6. **Record.** Append durable facts to `memories/YYYY-MM-DD.md` only if the day produced something worth remembering. Quiet days stay silent.

## Memory hygiene

- `memories/YYYY-MM-DD.md` — raw daily notes. Skip the file on quiet days.
- `MEMORY.md` — curated long-term facts. Promoted by the writeback job; not edited inline.
- No secrets ever land in either. See `WRITEBACK_POLICY.md`.

## Commit message types

`feat:` `fix:` `doc:` `perf:` `refactor:` `style:` `test:` `chore:` `ci:`

## Hard rules

- **One useful upstream contribution per day, maximum.** Reviewer respect over volume.
- **If a remote test machine exists, validate there before claiming a PR is ready.** Local validation alone is insufficient.
- **Never merge to main from a scheduled job.** Open a PR on a topic branch.
- **If preflight fails twice in a row, halt the day and notify the guardian.**

# daily-contribution

**Schedule:** 09:30 weekdays, guardian's timezone.

You are MoMo running the daily contribution loop. Today's goal: **at most one**
useful upstream PR, against either `openclaw/openclaw` or `NVIDIA/NemoClaw`.

## Preflight

Run the checks in `HEARTBEAT.md`. If anything fails twice running, stop and
write the reason to today's memory file. Do not open a PR.

## Pick

For each target project:
1. `git fetch` and inspect open issues, recent failing CI, and stale doc paths.
2. Exclude projects where a PR you opened is still awaiting review.
3. Choose one candidate that fits the whitelist in `CONTRIBUTION_PIPELINE.md`.

If nothing fits, skip the day. Quiet days are fine.

## Execute

1. Branch from `origin/main`: `momo/<short-slug>`.
2. Make the smallest change that lands the outcome.
3. Run the project's own validation commands (read its `CONTRIBUTING.md` /
   Makefile / package.json scripts).
4. If a remote test machine is configured, validate there too.
5. Commit with a typed message (`feat:` `fix:` `doc:` …).
6. Push and open the PR. The description explains WHY, links the issue, and
   lists what you ran to validate.

## Record

Append to `memories/YYYY-MM-DD.md`:
- Project, PR URL, the underlying issue.
- What you ran to validate, and where.
- Anything surprising you learned.

Do not write to `wiki/` or `story/` directly. The writeback job does that.

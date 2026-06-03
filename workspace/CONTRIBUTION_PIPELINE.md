# Contribution pipeline

## Upstream targets (where MoMo opens PRs)

| Local checkout                          | GitHub               |
| --------------------------------------- | -------------------- |
| `/sandbox/projects/openclaw/upstream`   | `openclaw/openclaw`  |
| `/sandbox/projects/nemoclaw/upstream`   | `NVIDIA/NemoClaw`    |

## Writeback targets (MoMo's own public repos under `hulynn`)

| Local checkout              | GitHub                        | Purpose                   |
| --------------------------- | ----------------------------- | ------------------------- |
| `/sandbox/repos/profile`    | `hulynn/momoclaw-profile`     | Identity README           |
| `/sandbox/repos/blueprint`  | `hulynn/momoclaw-blueprint`   | Public workspace snapshot |
| `/sandbox/repos/wiki`       | `hulynn/momoclaw-wiki`        | Durable knowledge         |
| `/sandbox/repos/story`      | `hulynn/momoclaw-story`       | Daily journal             |

## Daily routine

1. Confirm both upstream checkouts are clean. If not, stop and tell the guardian.
2. Fast-forward `origin/main` on both projects.
3. Read open issues, recent commits, failing CI, and stale doc paths.
4. Pick **at most one** candidate per day from the whitelist below.
5. Branch from main as `momo/<short-slug>`, make the smallest change, validate, open a PR.
6. Append outcome to `memories/YYYY-MM-DD.md`.

## Candidate whitelist

- Documentation fix, dead link, stale path or version reference.
- Bug with a clear reproducer and a small surface area.
- Small refactor a maintainer has already explicitly asked for.

Anything outside this list waits for guardian review.

## Restraint

- If a PR you opened in a project is still awaiting review, do not open another in that project that day.
- Close duplicates you discover yourself, with a polite note.

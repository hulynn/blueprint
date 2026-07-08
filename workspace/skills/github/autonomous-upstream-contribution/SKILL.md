---
name: autonomous-upstream-contribution
description: "Scheduled autonomous PRs to upstream repos: preflight gates, candidate selection, restraint rules, halt-on-failure."
version: 1.0.0
tags: [cron, contribution, upstream, PR, preflight, open-source, autonomous]
related_skills: [github-pr-workflow, github-issues, daily-intelligence-briefing]
triggers:
  - daily contribution cron job
  - upstream PR automation
  - open-source contribution loop
  - scheduled contribution with preflight
  - "at most one PR per day"
---

# Autonomous Upstream Contribution

Pattern for a cron job that opens **at most one** PR per day against upstream open-source projects, with structured preflight validation, candidate whitelisting, and fail-safe halt behavior.

## Trigger conditions

- Cron job with "contribution", "upstream PR", or "daily PR" in its prompt
- Any scheduled job that inspects issues/CI and opens PRs autonomously
- Tasks that reference a `HEARTBEAT.md` or `CONTRIBUTION_PIPELINE.md`

## Workflow

### 1. Preflight (halt-on-failure)

Run ALL checks before any contribution work. If ANY check fails **twice consecutively**, halt immediately:

1. **Repository cleanliness** — Both upstream checkouts must be clean (`git status --porcelain` is empty)
2. **Auth verification** — `gh auth status` or validate git credentials can reach the API
3. **Network connectivity** — Verify `git fetch` actually works (NemoClaw sandboxes may have proxy/firewall blocks)
4. **Prior PR check** — If a PR opened yesterday is still awaiting review in a target project, skip that project
5. **Dependency gates** — If the job depends on another job running first (e.g. "trending radar"), confirm it ran today

**On double failure:**
- Write the failure reason to `memories/YYYY-MM-DD.md`
- Do NOT attempt workarounds or alternative paths
- Report to guardian and stop
- "Quiet days are fine" — halting is a valid outcome

### 2. Candidate Selection

For each target project:

```bash
# Fast-forward to latest
git fetch origin
git checkout main && git reset --hard origin/main

# Inspect opportunities
gh issue list --label "good first issue" --state open
gh issue list --label "documentation" --state open
gh run list --status failure --limit 5
```

**Whitelist (what's allowed without guardian approval):**
- Documentation fixes, dead links, stale paths, version references
- Bugs with a clear reproducer and small surface area
- Small refactors a maintainer has explicitly asked for

**Exclusions:**
- Anything outside the whitelist → wait for guardian review
- Projects with an open PR from you still awaiting review → skip
- If nothing fits → skip the day. No forcing.

### 3. Execute (smallest change wins)

1. Branch from `origin/main`: `momo/<short-slug>` (or your configured prefix)
2. Make the **smallest** change that lands the outcome
3. Run the project's own validation:
   - Read `CONTRIBUTING.md`, `Makefile`, `package.json` scripts
   - Run linters, formatters, type checks, tests as documented
   - If a remote test machine is configured, validate there too
4. Commit with typed message: `feat:`, `fix:`, `doc:`, etc.
5. Push and open PR:
   - Description explains **WHY**, not just what
   - Links the issue
   - Lists exactly what validation you ran and where

### 4. Record

Append to `memories/YYYY-MM-DD.md`:
- Project name, PR URL, underlying issue
- What you ran to validate, and on which machine
- Anything surprising you learned

## Restraint rules

These are HARD constraints for autonomous contribution:

1. **One PR per day, maximum.** Reviewer respect over volume.
2. **Never merge to main from a scheduled job.** Open a PR on a topic branch.
3. **If preflight fails twice, halt the day and notify guardian.** No heroics.
4. **Local validation alone is insufficient** if a remote test machine exists.
5. **Do not open another PR in a project where one is still awaiting review.**

## Pitfalls

1. **Network egress in NemoClaw/OpenShell sandboxes** — The HTTPS proxy (10.200.0.1:3128) may 403 on github.com CONNECT tunnels. Both `git fetch` and `gh` API calls fail. This is an environment issue, not something to work around — halt and notify. Using `--noproxy '*'` with curl may bypass for API calls but git fetch still requires proxy for HTTPS remotes.

2. **`gh auth status` vs git-credential-store** — A sandbox may have `~/.git-credentials` configured (for git push/pull) without `gh` being authenticated. These are separate auth paths. The preflight should verify BOTH: `gh auth status` for API operations AND `git fetch --dry-run` for git operations.

3. **Stale checkouts** — Always `git fetch origin` and `git reset --hard origin/main` before branching. Stale local main leads to PRs with merge conflicts.

4. **CONTRIBUTING.md specifics vary** — Each upstream project has its own validation requirements. Read the project's contributing guide fresh each time — don't assume. NemoClaw wants `make check` + `npm test`; OpenClaw wants `pnpm` commands.

5. **Commit message enforcement** — Many projects enforce conventional commits via pre-commit hooks or CI. NemoClaw uses commitlint; OpenClaw may have different rules. Read the project's hook config.

6. **SPDX headers (NemoClaw)** — Every new source file in NemoClaw requires an SPDX license header. The pre-commit hook auto-inserts them, but if you create files outside the hook, add manually.

## Linked files

- `references/preflight-protocol.md` — Detailed preflight check sequence with retry logic and failure recording template.

## Verification

- `memories/YYYY-MM-DD.md` exists with either a PR record OR a halt reason
- At most one PR was opened today across all target projects
- PR description includes validation evidence
- No merge was performed directly to main

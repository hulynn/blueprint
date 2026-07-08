# Preflight Protocol

Structured pre-check sequence for autonomous contribution cron jobs. Every check gets exactly two attempts before halting.

## Check sequence

```
1. Repo cleanliness
   ├─ git -C <upstream_path> status --porcelain
   └─ Expect: empty output (no modified/untracked files)

2. GitHub auth
   ├─ gh auth status
   ├─ Fallback: grep github.com ~/.git-credentials → curl -H "Authorization: token ..." https://api.github.com/user
   └─ Expect: authenticated user response

3. Network connectivity (most common failure in sandboxes)
   ├─ git -C <upstream_path> fetch --dry-run
   ├─ curl -s -w "%{http_code}" --connect-timeout 10 https://api.github.com/
   └─ Expect: exit 0 / HTTP 200
   
   Common failure modes:
   - "CONNECT tunnel failed, response 403" → proxy blocking github.com
   - curl exit code 56 → connection reset / no route
   - curl HTTP 000 → DNS failure or total block

4. Prior PR check
   ├─ gh pr list --author @me --state open --repo <target>
   └─ Expect: no open PRs in the target project (or only in other projects)

5. Dependency gates (job-specific)
   ├─ Check memories/ for today's radar output
   └─ Expect: trending radar ran today (if configured as prerequisite)
```

## Retry logic

```
for each check:
    attempt 1 → run check
    if PASS → continue to next check
    if FAIL → wait 5 seconds → attempt 2
        if PASS → continue to next check
        if FAIL → HALT
```

## Halt procedure

When any check fails twice:

1. Determine the root cause (network? auth? dirty state?)
2. Write to `memories/YYYY-MM-DD.md`:

```markdown
# YYYY-MM-DD

## Daily contribution — halted at preflight

**Reason:** <one-line description of failure>

Checks failed:
- <check name> → <error message>
- <check name> → <error message> (if multiple)

Retried after 5-second delay — same result. Halting per HEARTBEAT.md policy.

No PR opened today. Guardian should investigate <specific thing to look at>.
```

3. Produce a guardian notification as your final response (for cron delivery)
4. Do NOT attempt workarounds, alternative auth methods, or creative bypasses

## Anti-patterns (things that waste time when halting)

- Trying `--noproxy '*'` when git fetch fails (git doesn't honor it the same way curl does)
- Attempting to re-authenticate `gh` when the API is unreachable
- Searching for alternative tokens or SSH keys
- Running the contribution anyway "offline" without being able to push
- Blaming the token when the real issue is network egress policy

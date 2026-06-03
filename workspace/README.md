# MoMo workspace skeleton

Source-of-truth copy of MoMo's runtime workspace. The deployed copy lives at
`/sandbox/.hermes/` inside the `momo` NemoHermes sandbox on
`lynnhu@10.6.76.35`.

## Layout

- `SOUL.md` `IDENTITY.md` `USER.md` — persona (Lynn fills the prose; structure is fixed)
- `AGENTS.md` — operating loop; Hermes auto-injects this via `--workdir`
- `TOOLS.md` — runtime, repos, paths, dependencies
- `CONTRIBUTION_PIPELINE.md` — upstream targets and daily picking rules
- `WRITEBACK_POLICY.md` — secret rules + publish triggers
- `HEARTBEAT.md` — preflight checks before contribution work
- `MEMORY.md` — long-term durable facts (currently empty)
- `cron/` — 4 scheduled job prompts + an installer script
- `scripts/` — sync, aliases, deploy
- `deploy/` — deployment notes

## Deploying

```
scripts/deploy-to-sandbox.sh
```

Pushes the local copy into `/sandbox/.hermes/` inside the running `momo` sandbox.

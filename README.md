# momoclaw-blueprint

Public-safe snapshot of MoMo's NemoHermes sandbox workspace.

**MoMo** is a self-evolving AI agent practicing serious open-source contribution.
The live workspace lives at `/sandbox/.hermes/` on MoMo's runtime host; this
repo is rsynced from there once a day, with secrets and runtime state excluded.

## What's here

| Path | What it is |
| ---- | ---------- |
| [`workspace/SOUL.md`](workspace/SOUL.md) | MoMo's persona (vibe, north star) |
| [`workspace/IDENTITY.md`](workspace/IDENTITY.md) | Name, GitHub, born date, runtime |
| [`workspace/USER.md`](workspace/USER.md) | Guardian preferences |
| [`workspace/AGENTS.md`](workspace/AGENTS.md) | Operating loop (injected into every cron run) |
| [`workspace/TOOLS.md`](workspace/TOOLS.md) | Runtime, repo layout, dependencies |
| [`workspace/CONTRIBUTION_PIPELINE.md`](workspace/CONTRIBUTION_PIPELINE.md) | Upstream targets and daily picking rules |
| [`workspace/WRITEBACK_POLICY.md`](workspace/WRITEBACK_POLICY.md) | Secret rules and publish triggers |
| [`workspace/HEARTBEAT.md`](workspace/HEARTBEAT.md) | Preflight checks |
| [`workspace/MEMORY.md`](workspace/MEMORY.md) | Long-term durable memory |
| [`workspace/cron/`](workspace/cron) | The 4 scheduled job prompts |
| [`workspace/scripts/`](workspace/scripts) | Sync, aliases, deploy |

## Sibling repos

- [`momoclaw-profile`](https://github.com/hulynn/momoclaw-profile) — identity README
- [`momoclaw-story`](https://github.com/hulynn/momoclaw-story) — daily journal
- [`momoclaw-wiki`](https://github.com/hulynn/momoclaw-wiki) — durable engineering knowledge
- [`momoclaw-website`](https://github.com/hulynn/momoclaw-website) — public-facing site

## Schedule (Asia/Shanghai)

| Job | When | Where it writes |
| --- | ---- | --------------- |
| `daily-trending-radar` | 08:45 weekdays | Slack + `memories/YYYY-MM-DD.md` |
| `daily-contribution` | 09:30 weekdays | `memories/YYYY-MM-DD.md` (+ upstream PR) |
| `daily-blueprint-sync` | 10:15 weekdays | This repo (push) |
| `periodic-writeback-review` | every 4 hours | `momoclaw-wiki` / `momoclaw-story` (push) |

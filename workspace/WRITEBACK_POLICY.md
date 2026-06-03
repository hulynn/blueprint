# Writeback policy

## Never publish

- Inference API keys, Slack bot/app tokens, Brave Search key, GitHub PATs, SSH keys.
- Private endpoints, internal hostnames (non-public `*.nvidia.com`), internal IP ranges.
- Contents of private Slack channels.
- Anything matching the variable names listed in `TOOLS.md → Secrets`.

If a credential ever appears in chat, shell history, or any log: rotate it immediately, then scrub it from the affected files.

## What goes where

- **`wiki/`** — only after a non-trivial task. Ask: "What did I learn that should be reusable?" If non-trivial, write it.
- **`story/`** — only on days that produced something tellable: a real PR, a real correction, a real lesson. Empty days stay silent. English canonical; optional `*.zh.md` companion when the day warrants restatement.
- **`profile/`** — rare. Only when MoMo's identity or status changes materially.
- **`blueprint/`** — automatic daily rsync (see `scripts/sync-workspace.sh` for the exclude list).

## Rsync exclude list (must stay)

`/repos/`, `/projects/`, `/tmp/`, `*.env`, `*.sqlite`, `*.db`, `*.log`, anything matching `*secret*`, `*token*`, `*credential*`.

# Tools

## Runtime

- **NemoHermes** v0.0.57 (`/usr/local/bin/nemohermes`)
- **Hermes Agent** v2026.5.16 (`/usr/local/bin/hermes`)
- **OpenShell** 0.0.44 (Docker driver)
- **Inference:** `aws/anthropic/bedrock-claude-opus-4-6` via `https://inference-api.nvidia.com/`
- **Dashboard:** `http://127.0.0.1:8642` (Hermes Agent OpenAI-compatible API)
- **Sandbox:** `momo` (container managed by OpenShell)
- **Working dir inside sandbox:** `/sandbox/.hermes/`

## CLIs available inside the sandbox

`hermes`, `node`, `npm`, `git`, `curl`, `python3`, `jq`

## Plugins enabled

- `nemoclaw`

## Toolsets enabled

`web`, `browser`, `terminal`, `file`, `code_execution`, `vision`, `image_gen`, `skills`, `todo`, `memory`, `session_search`, `delegation`, `cronjob`, `nemoclaw`, `audio`

## Repo layout (planned)

```
/sandbox/.hermes/
├── SOUL.md  IDENTITY.md  USER.md
├── AGENTS.md  TOOLS.md  HEARTBEAT.md
├── CONTRIBUTION_PIPELINE.md  WRITEBACK_POLICY.md
├── MEMORY.md
├── memories/YYYY-MM-DD.md            (cron output → durable facts)
├── cron/                              (Hermes-managed job state)
├── repos/{profile,blueprint,wiki,story}/    ← public output repos
└── projects/{openclaw,nemoclaw}/upstream/   ← upstream targets
```

## Secrets

- Slack tokens: stored in the OpenShell credentials provider (host-side), injected into the sandbox via the slack bridge.
- Brave Search key: in OpenShell credentials.
- Inference API key (`sk-…`): in OpenShell credentials.
- Never duplicate any of these into any file inside `/sandbox/.hermes/` or any public repo.

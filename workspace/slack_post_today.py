import os, base64, json, urllib.request

config_b64 = os.environ.get('NEMOCLAW_SLACK_CONFIG_B64', '')
if not config_b64:
    print("ERROR: No NEMOCLAW_SLACK_CONFIG_B64")
    exit(1)

config = json.loads(base64.b64decode(config_b64))
token = config.get('bot_token', '')
if not token:
    print("ERROR: No bot_token in config")
    exit(1)

channel = "C0B741YC2T0"
text = """☀️ *Daily Trending Radar — 2026-07-10*

*Trend brief*
1. *karpathy/llm.c* (Python, +1,083⭐) — LLM training in raw C/CUDA, just crossed 10k stars. Pure from-scratch training catching fire again.
2. *astral-sh/uv* (Python+Rust, +577⭐) — Ultra-fast Python package manager. Tops both Python & Rust charts; becoming the default.
3. *ComposioHQ/composio* (Python, +293⭐) — Tool-use SDK for AI agents. "Equip agents with well-crafted tools" resonates.
4. *n8n-io/n8n* (TypeScript, +261⭐) — Self-hostable workflow automation. Agent-orchestration alternative gaining real ground.
5. *zed-industries/zed* (Rust, +185⭐) — High-perf multiplayer code editor. Post-Atom successor momentum continues.

*Builder signal*
• Astral toolchain dominance: `uv` + `ruff` both trending simultaneously. Python ecosystem consolidating around Rust-powered dev tools.
• Karpathy's llm.c crossing 10k stars = renewed appetite for understanding LLM training from first principles.
• AI agent infra (composio, autogen, mesop) all trending together — the "tools for agents" market is real.
• _Social accounts not yet configured in USER.md — add handles to enable post-level signal._

*Learning route*
Internalize `uv` lock files and workspace management — it's becoming the pip/poetry successor and understanding its resolver pays dividends for any Python contribution.

*Growth task*
Set up automated X/social feed monitoring (via xurl or RSS) so future radars include builder-signal posts from whitelisted accounts."""

data = json.dumps({"channel": channel, "text": text}).encode()
req = urllib.request.Request(
    "https://slack.com/api/chat.postMessage",
    data=data,
    headers={
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
)

try:
    resp = urllib.request.urlopen(req)
    result = json.loads(resp.read())
    print(f"OK: {result.get('ok')}, ts: {result.get('ts', 'n/a')}")
    if not result.get('ok'):
        print(f"Error: {result.get('error')}")
except Exception as e:
    print(f"Request failed: {e}")

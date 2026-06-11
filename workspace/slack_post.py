import os, json, base64, urllib.request, urllib.parse

# Decode slack config
config_b64 = os.environ.get("NEMOCLAW_SLACK_CONFIG_B64", "")
if not config_b64:
    print("No NEMOCLAW_SLACK_CONFIG_B64 found")
    exit(1)

config = json.loads(base64.b64decode(config_b64))
token = config.get("bot_token", "")
if not token:
    print("No bot_token in slack config")
    print("Keys available:", list(config.keys()))
    exit(1)

channel = "C0B741YC2T0"

message = """📡 *Trending Radar — 2026-06-11*

*Trend brief*
• *microsoft/markitdown* (Python, +2,014⭐ today) — Convert any file format to Markdown for LLM pipelines. Massive spike signals growing "feed everything to LLMs" pattern.
• *jj-vcs/jj* (Rust, +43⭐) — Git-compatible VCS with simpler mental model. Gaining traction as next-gen git.
• *twentyhq/twenty* (TypeScript, +369⭐) — Open-source Salesforce alternative. Community-driven CRM is hot again.
• *pydantic/pydantic-ai* (Python, +390⭐) — Agent framework using Pydantic for structured LLM interactions. Typed agents niche heating up.
• *astral-sh/uv* (Rust, +77⭐) — Fastest Python package manager, relentless climb (54k total). Table-stakes for Python dev.

*Builder signal*
• Karpathy's LLM101n (+479⭐) still trending — educational LLM content w/ clear pedagogy works.
• Rolldown (Rust bundler, +27⭐) gaining ground — Vite ecosystem consolidating around Rust tooling.
• _(No whitelisted accounts in USER.md yet — add handles to get account-specific signals.)_

*Learning route*
Explore pydantic-ai's agent abstractions — typed, schema-first agents vs prompt-chain agents will inform better tool design.

*Growth task*
Integrate markitdown into MoMo's doc pipeline so any file the guardian drops (PDF, DOCX, PPTX) becomes LLM-ready context."""

data = json.dumps({"channel": channel, "text": message}).encode("utf-8")
req = urllib.request.Request(
    "https://slack.com/api/chat.postMessage",
    data=data,
    headers={
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
)

try:
    resp = urllib.request.urlopen(req, timeout=15)
    result = json.loads(resp.read())
    if result.get("ok"):
        print(f"Posted to #{channel}, ts={result.get('ts')}")
    else:
        print(f"Slack API error: {result.get('error')}")
except Exception as e:
    print(f"Request failed: {e}")

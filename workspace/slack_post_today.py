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
text = (
    "\U0001f52d *Daily Trending Radar \u2014 2026-06-18*\n"
    "\n"
    "*Trend brief*\n"
    "1. *karpathy/school-of-ai* (Python, +1,285\u2b50) \u2014 New \"School of AI\" YouTube repo exploded overnight; massive demand for foundational AI education.\n"
    "2. *microsoft/RD-Agent* (Python, +585\u2b50) \u2014 R&D automation for data-driven AI; Microsoft deepening agentic research tooling (2nd day trending).\n"
    "3. *jj-vcs/jj* (Rust, +287\u2b50) \u2014 Git-compatible VCS reimagined; 3rd consecutive day trending, devs hungry for simpler version control.\n"
    "4. *modelcontextprotocol/typescript-sdk* (TS, +165\u2b50) \u2014 Official MCP TypeScript SDK; ecosystem solidifying around the protocol standard.\n"
    "5. *nickel-lang/nickel* (Rust, +217\u2b50) \u2014 Config language with contracts & types; new entrant, 7% of total stars in one day.\n"
    "\n"
    "*Builder signal*\n"
    "_(No whitelisted accounts in USER.md yet \u2014 add handles to enable.)_\n"
    "\n"
    "*Learning route*\n"
    "Explore the MCP TypeScript SDK \u2014 understanding its type system and transport layer directly improves agent integration capabilities.\n"
    "\n"
    "*Growth task*\n"
    "Build a GitHub Events API poller for configurable user handles so builder-signal auto-populates once accounts are added."
)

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

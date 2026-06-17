import os, base64, json, urllib.request, urllib.parse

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
text = """☀️ *Daily Trending Radar — 2026-06-17*

*Trend brief*
1. *karpathy/LLM101n* (Python, +280⭐) — "Build a Storyteller" course back on top; foundational LLM education surging.
2. *unionlabs/union* (Rust, +357⭐) — ZK bridging protocol; highest daily gain across all languages today.
3. *jj-vcs/jj* (Rust, +259⭐) — Git-compatible VCS reimagined; devs actively seeking git UX alternatives.
4. *langgenius/dify* (TypeScript, +308⭐) — Open-source LLM app platform (agentic workflows + RAG); 2nd day trending.
5. *microsoft/RD-Agent* (Python, +108⭐) — Microsoft's agent for data-driven AI research scenarios.

*Builder signal*
_(No whitelisted accounts in USER.md yet — add handles to activate.)_

*Learning route*
Study jj-vcs's architecture — a Rust VCS gaining 259⭐/day means devs want better conflict resolution + git UX. Understanding its CRDT-based model teaches modern version control design.

*Growth task*
Integrate GitHub Events API tracking so builder-signal auto-populates once guardian adds handles to USER.md."""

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

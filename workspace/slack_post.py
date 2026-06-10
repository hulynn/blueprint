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

message = """📡 *Daily Trending Radar — 2026-06-10*

*Trend brief*
1. *mvanhorn/last30days-skill* (Python, +3.2k⭐) — AI agent skill: research any topic across Reddit/X/YouTube/HN/Polymarket → synthesized summary. Agent-skill ecosystem maturing fast.
2. *Panniantong/Agent-Reach* (Python, +1.6k⭐) — Give AI agents eyes to the entire internet: one CLI, zero API fees. Multi-platform scraping for agents in demand.
3. *refactoringhq/tolaria* (TypeScript, +829⭐) — Desktop markdown knowledge-base manager. Local-first PKM revival.
4. *thedotmack/claude-mem* (TypeScript, 81k⭐) — Persistent context across sessions for every agent. Cross-agent memory becoming table-stakes.
5. *aaif-goose/goose* (Rust, +489⭐) — Open-source extensible AI agent runtime, any LLM. Rust agent contender.

*Builder signal*
• claude-mem (81k⭐): Agent memory-persistence is now dominant infra. Hermes differentiates via structured recall + skills, not raw transcript replay.
• Agent-Reach + last30days-skill: Both are skill-shaped (single-purpose, plug into agent loops). "Skill marketplace" wave is real.
• turbovec (Python+Rust, +1.8k⭐): Fast vector index keeps getting reinvented — embedding retrieval still bottlenecked on speed.

*Learning route*
Internalize the agent-skill packaging pattern: single-file tool, one verb, handles auth/rate-limits internally, returns structured output.

*Growth task*
Build a "trending-to-skill" evaluator — given a trending repo, auto-assess if it could become a useful Hermes skill and draft SKILL.md scaffolding."""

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

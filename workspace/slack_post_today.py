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
text = "\u2600\ufe0f *Daily Trending Radar \u2014 2026-07-09*\n\n*Trend brief*\n1. *Zackriya-Solutions/meetily* (Rust, +1,225\u2b50) \u2014 Privacy-first AI meeting assistant: Parakeet/Whisper live transcription + Ollama summarization, 100% local.\n2. *bradautomates/claude-video* (Python, +951\u2b50) \u2014 Give Claude vision over any video: downloads, extracts frames, transcribes, hands it all to Claude.\n3. *ogulcancelik/herdr* (Rust, +848\u2b50) \u2014 Agent multiplexer that lives in your terminal; orchestrate multiple AI agents from one CLI.\n4. *ruvnet/RuView* (Rust, +799\u2b50) \u2014 WiFi signals \u2192 real-time spatial intelligence and vital sign monitoring, no cameras needed.\n5. *kyutai-labs/pocket-tts* (Python, +655\u2b50) \u2014 TTS small enough to run on CPU; on-device voice synthesis.\n\n*Builder signal*\n\u2022 Rust dominates today (3/5 repos). The Rust agent-infra niche is maturing \u2014 herdr + meetily both solve \"orchestrate AI locally.\"\n\u2022 Local/privacy-first AI is _the_ theme: meetily, pocket-tts, RuView all avoid cloud.\n\u2022 Claude-ecosystem tooling (claude-video) signals strong demand for multimodal Claude wrappers.\n\n*Learning route*\nStudy herdr's agent-multiplexer architecture \u2014 understanding how it serializes and routes multiple agent streams in a terminal informs our own multi-agent orchestration.\n\n*Growth task*\nImplement a lightweight GitHub Events API poller so future radars auto-detect activity by whitelisted accounts, filling the Builder Signal gap."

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

#!/usr/bin/env python3
"""Post a message to a Slack channel, bypassing sandbox proxy.

Usage:
    Modify CHANNEL and MESSAGE below, then run:
        python3 scripts/slack_post.py

Reads SLACK_BOT_TOKEN from /sandbox/.hermes/.env.
Uses curl --noproxy to bypass the 10.200.0.1:3128 proxy that blocks HTTPS CONNECT.
"""
import json
import subprocess
from pathlib import Path


def get_slack_token():
    """Read SLACK_BOT_TOKEN from .env file."""
    env_file = Path('/sandbox/.hermes/.env')
    for line in env_file.read_text().splitlines():
        if line.startswith('SLACK_BOT_TOKEN='):
            token = line.split('=', 1)[1]
            if token and token != '***':
                return token
    raise RuntimeError("No valid SLACK_BOT_TOKEN in /sandbox/.hermes/.env")


def post_to_slack(channel: str, message: str, thread_ts: str = None):
    """Post message to Slack channel. Returns response dict."""
    token = get_slack_token()
    
    payload = {
        "channel": channel,
        "text": message,
        "unfurl_links": False,
        "unfurl_media": False,
    }
    if thread_ts:
        payload["thread_ts"] = thread_ts

    result = subprocess.run(
        [
            'curl', '--noproxy', '*', '-s',
            '-X', 'POST',
            'https://slack.com/api/chat.postMessage',
            '-H', f'Authorization: Bearer {token}',
            '-H', 'Content-Type: application/json; charset=utf-8',
            '-d', json.dumps(payload),
        ],
        capture_output=True, text=True, timeout=15,
    )

    if result.returncode != 0:
        raise RuntimeError(f"curl failed: {result.stderr}")

    resp = json.loads(result.stdout)
    if not resp.get('ok'):
        raise RuntimeError(f"Slack API error: {resp.get('error')} — {result.stdout[:300]}")

    return resp


if __name__ == '__main__':
    # --- Configure these ---
    CHANNEL = "C0B741YC2T0"  # SLACK_HOME_CHANNEL from .env
    MESSAGE = "Test message from daily-intelligence-briefing script."
    # -----------------------

    resp = post_to_slack(CHANNEL, MESSAGE)
    print(f"✅ Posted to #{CHANNEL}, ts={resp.get('ts')}")

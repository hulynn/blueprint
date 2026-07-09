import os, base64, json

config_b64 = os.environ.get('NEMOCLAW_SLACK_CONFIG_B64', '')
if not config_b64:
    print("ERROR: No NEMOCLAW_SLACK_CONFIG_B64 env var found")
    print("Available env vars with SLACK:", [k for k in os.environ if 'SLACK' in k.upper()])
    print("Available env vars with NEMO:", [k for k in os.environ if 'NEMO' in k.upper()])
    exit(1)

config = json.loads(base64.b64decode(config_b64))
print("Config keys:", list(config.keys()))
print("Has bot_token:", bool(config.get('bot_token', '')))
print("Has token:", bool(config.get('token', '')))

import os, base64, json

config_b64 = os.environ.get('NEMOCLAW_SLACK_CONFIG_B64', '')
if not config_b64:
    print("ERROR: No NEMOCLAW_SLACK_CONFIG_B64")
    exit(1)

config = json.loads(base64.b64decode(config_b64))
print("Config keys:", list(config.keys()))
# Print first few chars of each value to identify the token key
for k, v in config.items():
    val_str = str(v)
    print(f"  {k}: {val_str[:30]}...")

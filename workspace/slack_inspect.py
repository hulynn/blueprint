import os, base64, json

config_b64 = os.environ.get('NEMOCLAW_SLACK_CONFIG_B64', '')
if not config_b64:
    print("ERROR: No NEMOCLAW_SLACK_CONFIG_B64")
    exit(1)

config = json.loads(base64.b64decode(config_b64))
# Print keys at all levels, redacting values
def show_keys(d, prefix=""):
    for k, v in d.items():
        if isinstance(v, dict):
            print(f"{prefix}{k}: {{dict with keys: {list(v.keys())}}}")
            show_keys(v, prefix + "  ")
        elif isinstance(v, list):
            print(f"{prefix}{k}: [list, len={len(v)}]")
            if v and isinstance(v[0], dict):
                print(f"{prefix}  [0] keys: {list(v[0].keys())}")
        elif isinstance(v, str):
            print(f"{prefix}{k}: '{v[:15]}...' (len={len(v)})" if len(v) > 15 else f"{prefix}{k}: '{v}'")
        else:
            print(f"{prefix}{k}: {v}")

show_keys(config)

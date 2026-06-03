#!/usr/bin/env bash
# Push local workspace docs into the momo sandbox at lynnhu@10.6.76.35.
# Run from your Mac in nemoclaw-qa/momo/.
set -euo pipefail

JUMP="root@testmind-dev.nvidia.com"
HOST="lynnhu@10.6.76.35"
PASS_FILE="${MOMO_PASS_FILE:-/tmp/.momo_pf}"
[[ -f "$PASS_FILE" ]] || { echo "Missing $PASS_FILE (one-line password, chmod 600)"; exit 1; }

REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
echo "Local workspace: $REPO_ROOT"

SSH() { sshpass -f "$PASS_FILE" ssh -J "$JUMP" "$HOST" "$@"; }
SCP() { sshpass -f "$PASS_FILE" scp -o "ProxyJump=$JUMP" "$@"; }

SSH 'rm -rf ~/momo-stage && mkdir -p ~/momo-stage/cron ~/momo-stage/scripts'

for f in "$REPO_ROOT"/*.md; do
  SCP "$f" "$HOST:~/momo-stage/$(basename "$f")"
done
for f in "$REPO_ROOT"/cron/*.md "$REPO_ROOT"/cron/*.sh; do
  [[ -e "$f" ]] || continue
  SCP "$f" "$HOST:~/momo-stage/cron/$(basename "$f")"
done
for f in "$REPO_ROOT"/scripts/*.sh; do
  SCP "$f" "$HOST:~/momo-stage/scripts/$(basename "$f")"
done

SSH 'CID=$(docker ps --filter "name=openshell-momo" --format "{{.ID}}" | head -1)
echo "container: $CID"
docker cp ~/momo-stage/. "$CID":/sandbox/.hermes/
docker exec "$CID" chown -R sandbox:sandbox \
  /sandbox/.hermes/SOUL.md /sandbox/.hermes/IDENTITY.md /sandbox/.hermes/USER.md \
  /sandbox/.hermes/AGENTS.md /sandbox/.hermes/TOOLS.md /sandbox/.hermes/HEARTBEAT.md \
  /sandbox/.hermes/CONTRIBUTION_PIPELINE.md /sandbox/.hermes/WRITEBACK_POLICY.md \
  /sandbox/.hermes/MEMORY.md /sandbox/.hermes/README.md \
  /sandbox/.hermes/cron /sandbox/.hermes/scripts 2>/dev/null || true
docker exec "$CID" chmod +x /sandbox/.hermes/cron/_install.sh /sandbox/.hermes/scripts/*.sh 2>/dev/null || true
echo "--- deployed tree ---"
docker exec "$CID" ls -la /sandbox/.hermes/ | head -30'

echo "Done."

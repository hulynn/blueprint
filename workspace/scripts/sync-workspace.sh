#!/usr/bin/env bash
# Rsync /sandbox/.hermes → /sandbox/repos/blueprint/workspace with secret excludes.
set -euo pipefail

WORKSPACE="${WORKSPACE:-/sandbox/.hermes}"
DEST="${DEST:-/sandbox/repos/blueprint/workspace}"

mkdir -p "$DEST"

rsync -a --delete \
  --exclude '/repos/' \
  --exclude '/projects/' \
  --exclude '/tmp/' \
  --exclude '/sessions/' \
  --exclude '/logs/' \
  --exclude '/lsp/' \
  --exclude '/plugins/' \
  --exclude '.env' \
  --exclude '*.sqlite' \
  --exclude '*.db' \
  --exclude '*.log' \
  --exclude '*secret*' \
  --exclude '*token*' \
  --exclude '*credential*' \
  --exclude '.tick.lock' \
  --exclude 'gateway.pid' \
  --exclude 'gateway.lock' \
  --exclude 'auth.lock' \
  --exclude 'gateway_state.json' \
  --exclude '.update_check' \
  --exclude '.config-hash' \
  --exclude '*.db-wal' \
  --exclude '*.db-shm' \
  --exclude '*.bak' \
  --exclude '*.bak.*' \
  --exclude '__pycache__/' \
  --exclude '*.pyc' \
  --exclude '.skills_prompt_snapshot.json' \
  --exclude '.tirith-install-failed' \
  --exclude 'runtime/' \
  --exclude 'cache/' \
  --exclude 'image_cache/' \
  --exclude 'audio_cache/' \
  "$WORKSPACE/" "$DEST/"

echo "Synced $WORKSPACE → $DEST"

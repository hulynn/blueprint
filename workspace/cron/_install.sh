#!/usr/bin/env bash
# Register MoMo's 4 cron jobs inside the momo sandbox.
# Run from inside the sandbox (as root via docker exec).
set -euo pipefail

WORKDIR="${WORKDIR:-/sandbox/.hermes}"
CHANNEL="${SLACK_CHANNEL:-C0B741YC2T0}"

# Schedules: Hermes cron runs in container TZ (UTC). Guardian is Asia/Shanghai (UTC+8).
# SH 08:45 = UTC 00:45, SH 09:30 = UTC 01:30, SH 10:15 = UTC 02:15.

# Slack delivery target — Hermes routing form may differ between versions.
# Adjust after the first dry run if delivery does not land in Slack.
DELIVER_SLACK="slack:${CHANNEL}"
DELIVER_LOCAL="local"

prompt_file() { cat "${WORKDIR}/cron/$1.md"; }

hermes cron create '45 0 * * 1-5' "$(prompt_file daily-trending-radar)" \
  --name daily-trending-radar \
  --workdir "$WORKDIR" \
  --deliver "$DELIVER_SLACK"

hermes cron create '30 1 * * 1-5' "$(prompt_file daily-contribution)" \
  --name daily-contribution \
  --workdir "$WORKDIR" \
  --deliver "$DELIVER_LOCAL"

hermes cron create '15 2 * * 1-5' "$(prompt_file daily-blueprint-sync)" \
  --name daily-blueprint-sync \
  --workdir "$WORKDIR" \
  --deliver "$DELIVER_LOCAL"

hermes cron create 'every 4h' "$(prompt_file periodic-writeback-review)" \
  --name periodic-writeback-review \
  --workdir "$WORKDIR" \
  --deliver "$DELIVER_LOCAL"

echo "--- jobs ---"
hermes cron list

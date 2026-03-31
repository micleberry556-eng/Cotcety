#!/usr/bin/env bash
set -euo pipefail
INSTALL_DIR="${INSTALL_DIR:-/opt/sotset}"; cd "$INSTALL_DIR"
echo "=== SotSet Upgrade ==="
[[ "${1:-}" != "--no-backup" ]] && ./deploy/scripts/backup.sh
git pull --ff-only 2>/dev/null || true
docker compose build --quiet
docker compose run --rm backend alembic upgrade head || echo "Migration warning"
docker compose up -d
echo "=== Upgrade complete ==="

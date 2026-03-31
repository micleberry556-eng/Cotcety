#!/usr/bin/env bash
set -euo pipefail
INSTALL_DIR="${INSTALL_DIR:-/opt/sotset}"; BACKUP_DIR="${BACKUP_DIR:-/data/backups}"
TIMESTAMP=$(date +%Y%m%d_%H%M%S); BACKUP_PATH="$BACKUP_DIR/$TIMESTAMP"
mkdir -p "$BACKUP_PATH"; cd "$INSTALL_DIR"
echo "[BACKUP] $(date) Dumping PostgreSQL..."
docker compose exec -T postgres pg_dump -U sotset -Fc sotset > "$BACKUP_PATH/postgres.dump" || echo "PG dump failed"
echo "[BACKUP] Saving Redis..."
docker compose exec -T redis redis-cli BGSAVE >/dev/null 2>&1 || true
sleep 2; docker compose cp redis:/data/dump.rdb "$BACKUP_PATH/redis.rdb" 2>/dev/null || true
echo "[BACKUP] Cleaning old backups..."
find "$BACKUP_DIR" -maxdepth 1 -type d -mtime +30 -exec rm -rf {} \; 2>/dev/null || true
echo "[BACKUP] Complete: $BACKUP_PATH ($(du -sh "$BACKUP_PATH" | cut -f1))"

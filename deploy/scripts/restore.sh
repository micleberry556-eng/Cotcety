#!/usr/bin/env bash
set -euo pipefail
BACKUP_PATH="${1:-}"; INSTALL_DIR="${INSTALL_DIR:-/opt/sotset}"
[[ -z "$BACKUP_PATH" ]] && { echo "Usage: $0 <backup-dir>"; ls -1d /data/backups/*/ 2>/dev/null; exit 1; }
[[ -d "$BACKUP_PATH" ]] || { echo "Not found: $BACKUP_PATH"; exit 1; }
read -rp "This will overwrite the database. Continue? (yes/no): " CONFIRM
[[ "$CONFIRM" == "yes" ]] || exit 0
cd "$INSTALL_DIR"
[[ -f "$BACKUP_PATH/postgres.dump" ]] && { echo "Restoring PostgreSQL..."; docker compose exec -T postgres dropdb -U sotset --if-exists sotset; docker compose exec -T postgres createdb -U sotset sotset; docker compose exec -T postgres pg_restore -U sotset -d sotset < "$BACKUP_PATH/postgres.dump" || true; }
[[ -f "$BACKUP_PATH/redis.rdb" ]] && { echo "Restoring Redis..."; docker compose stop redis; docker compose cp "$BACKUP_PATH/redis.rdb" redis:/data/dump.rdb; docker compose start redis; }
docker compose restart backend
echo "Restore complete from: $BACKUP_PATH"

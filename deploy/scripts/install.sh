#!/usr/bin/env bash
set -euo pipefail
DOMAIN="${1:-sotset.local}"; INSTALL_DIR="/opt/sotset"
RED='\033[0;31m'; GREEN='\033[0;32m'; NC='\033[0m'
log() { echo -e "${GREEN}[INFO]${NC} $*"; }; error() { echo -e "${RED}[ERROR]${NC} $*"; exit 1; }
[[ $EUID -ne 0 ]] && error "Run as root"
log "Installing SotSet Social Network..."
# Check requirements
TOTAL_RAM_MB=$(($(grep MemTotal /proc/meminfo | awk '{print $2}') / 1024))
[[ $TOTAL_RAM_MB -lt 2048 ]] && error "Need at least 2GB RAM (have ${TOTAL_RAM_MB}MB)"
log "RAM: ${TOTAL_RAM_MB}MB, CPUs: $(nproc)"
# Install Docker if needed
if ! command -v docker &>/dev/null; then
    log "Installing Docker..."
    curl -fsSL https://get.docker.com | sh
    systemctl enable --now docker
fi
log "Docker: $(docker --version)"
# Setup directories
mkdir -p "$INSTALL_DIR" /data/sotset/{media,postgres,redis} /data/backups /var/log/sotset
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SOURCE_DIR="$(cd "$SCRIPT_DIR/../.." && pwd)"
[[ -f "$SOURCE_DIR/docker-compose.yml" ]] && cp -r "$SOURCE_DIR"/* "$INSTALL_DIR/" 2>/dev/null || true
# Generate .env if needed
ENV_FILE="$INSTALL_DIR/.env"
if [[ ! -f "$ENV_FILE" ]]; then
    SECRET_KEY=$(openssl rand -hex 32); JWT_SECRET=$(openssl rand -hex 32)
    PG_PASS=$(openssl rand -hex 16); REDIS_PASS=$(openssl rand -hex 16)
    RMQ_PASS=$(openssl rand -hex 16); MEILI_KEY=$(openssl rand -hex 16)
    ADMIN_PASS=$(openssl rand -base64 12)
    cat > "$ENV_FILE" << EOF
APP_NAME=SotSet
APP_ENV=production
APP_URL=https://${DOMAIN}
SECRET_KEY=${SECRET_KEY}
POSTGRES_HOST=postgres
POSTGRES_PORT=5432
POSTGRES_DB=sotset
POSTGRES_USER=sotset
POSTGRES_PASSWORD=${PG_PASS}
REDIS_HOST=redis
REDIS_PORT=6379
REDIS_PASSWORD=${REDIS_PASS}
RABBITMQ_HOST=rabbitmq
RABBITMQ_PORT=5672
RABBITMQ_USER=sotset
RABBITMQ_PASSWORD=${RMQ_PASS}
RABBITMQ_VHOST=sotset
SEARCH_ENGINE=meilisearch
MEILISEARCH_HOST=http://meilisearch:7700
MEILISEARCH_KEY=${MEILI_KEY}
JWT_SECRET=${JWT_SECRET}
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=30
JWT_REFRESH_TOKEN_EXPIRE_DAYS=30
MEDIA_ROOT=/data/media
ADMIN_EMAIL=admin@${DOMAIN}
ADMIN_PASSWORD=${ADMIN_PASS}
GRAFANA_ADMIN_PASSWORD=$(openssl rand -hex 12)
BACKUP_PATH=/data/backups
EOF
    chmod 600 "$ENV_FILE"
    log "Config generated. Admin: admin@${DOMAIN} / ${ADMIN_PASS}"
fi
# Generate SSL
SSL_DIR="$INSTALL_DIR/infrastructure/ssl/certs"
mkdir -p "$SSL_DIR"
[[ ! -f "$SSL_DIR/sotset.crt" ]] && openssl req -x509 -nodes -days 365 -newkey rsa:2048 -keyout "$SSL_DIR/sotset.key" -out "$SSL_DIR/sotset.crt" -subj "/CN=$DOMAIN" 2>/dev/null
# Build and start
cd "$INSTALL_DIR"
log "Building and starting services..."
docker compose build --quiet 2>&1
docker compose up -d
# Systemd service
cat > /etc/systemd/system/sotset.service << EOF
[Unit]
Description=SotSet Social Network
Requires=docker.service
After=docker.service
[Service]
Type=oneshot
RemainAfterExit=yes
WorkingDirectory=${INSTALL_DIR}
ExecStart=/usr/bin/docker compose up -d
ExecStop=/usr/bin/docker compose down
[Install]
WantedBy=multi-user.target
EOF
systemctl daemon-reload && systemctl enable sotset.service
# Backup cron
echo "0 3 * * * root ${INSTALL_DIR}/deploy/scripts/backup.sh >> /var/log/sotset/backup.log 2>&1" > /etc/cron.d/sotset-backup
log "Installation complete! Access: https://${DOMAIN}"

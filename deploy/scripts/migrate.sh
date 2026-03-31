#!/usr/bin/env bash
set -euo pipefail
INSTALL_DIR="${INSTALL_DIR:-/opt/sotset}"; ACTION="${1:-upgrade}"; shift || true; cd "$INSTALL_DIR"
case "$ACTION" in
    upgrade) docker compose run --rm backend alembic upgrade "${1:-head}" ;;
    downgrade) docker compose run --rm backend alembic downgrade "${1:--1}" ;;
    generate) docker compose run --rm backend alembic revision --autogenerate -m "${1:-auto}" ;;
    history) docker compose run --rm backend alembic history --verbose ;;
    current) docker compose run --rm backend alembic current ;;
    *) echo "Usage: $0 {upgrade|downgrade|generate|history|current}" ;;
esac

# Руководство по развёртыванию SotSet

## Требования
- Docker 24+, Docker Compose v2
- 4+ ГБ RAM, 2+ CPU, 20+ ГБ диска
- Debian 11+ / Ubuntu 20.04+ / CentOS 8+

## Быстрый старт
```bash
cp .env.example .env  # отредактируйте
docker compose up -d
docker compose run --rm backend alembic upgrade head
```

## Автоматическая установка
```bash
sudo ./deploy/scripts/install.sh your-domain.com
```

## Kubernetes
```bash
helm install sotset deploy/helm/sotset/ --set global.domain=your-domain.com
```

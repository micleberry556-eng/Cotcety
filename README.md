# СотСеть (SotSet) — Самодостаточная социальная сеть

Полнофункциональная, масштабируемая социальная сеть для развёртывания на собственных серверах (on-premise).

## Возможности

- Регистрация, авторизация (JWT + 2FA TOTP), профили, приватность
- Друзья/подписчики, заявки, блокировки
- Лента новостей, посты, комментарии, лайки, репосты
- Личные и групповые сообщения
- Группы (публичные, приватные, закрытые)
- Загрузка медиа (фото, видео, аудио)
- Поиск по пользователям, постам, группам
- Админ-панель: управление пользователями, модерация, аналитика, аудит
- Мониторинг: Prometheus + Grafana
- Локализация: русский (по умолчанию) и английский

## Стек

| Компонент | Технология |
|-----------|-----------|
| Backend | Python 3.12, FastAPI, SQLAlchemy 2.0, Alembic |
| Frontend | React 18, TypeScript, Next.js 14, Tailwind CSS |
| БД | PostgreSQL 16, Redis 7, RabbitMQ 3.13, Meilisearch 1.7 |
| Прокси | Nginx 1.25 |
| Мониторинг | Prometheus, Grafana |
| Контейнеры | Docker, Docker Compose, Kubernetes (Helm) |
| Автоматизация | Ansible, Bash |

## Быстрый старт

```bash
git clone https://github.com/protasovvalera84-stack/Sotset-.git
cd Sotset-
cp .env.example .env  # отредактируйте пароли
docker compose up -d
docker compose run --rm backend alembic upgrade head
```

## Автоматическая установка

```bash
sudo ./deploy/scripts/install.sh --domain your-domain.com
```

## API документация

- Swagger UI: `http://localhost:8000/api/docs`
- ReDoc: `http://localhost:8000/api/redoc`

## Администрирование

```bash
systemctl status sotset          # статус
docker compose logs -f backend   # логи
./deploy/scripts/backup.sh       # бэкап
./deploy/scripts/restore.sh DIR  # восстановление
./deploy/scripts/migrate.sh upgrade  # миграции
./deploy/scripts/upgrade.sh      # обновление
```

## Лицензия

AGPL-3.0

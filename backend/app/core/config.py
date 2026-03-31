"""Application configuration loaded from environment variables."""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Central configuration for the SotSet backend."""

    # General
    app_name: str = "SotSet"
    app_env: str = "production"
    app_debug: bool = False
    app_url: str = "http://localhost"
    secret_key: str = "change-me"

    # Database
    postgres_host: str = "localhost"
    postgres_port: int = 5432
    postgres_db: str = "sotset"
    postgres_user: str = "sotset"
    postgres_password: str = "change-me"

    @property
    def database_url(self) -> str:
        return (
            f"postgresql+asyncpg://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )

    @property
    def database_url_sync(self) -> str:
        return (
            f"postgresql+psycopg2://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )

    # Redis
    redis_host: str = "localhost"
    redis_port: int = 6379
    redis_password: str = ""

    @property
    def redis_url(self) -> str:
        auth = f":{self.redis_password}@" if self.redis_password else ""
        return f"redis://{auth}{self.redis_host}:{self.redis_port}/0"

    # RabbitMQ
    rabbitmq_host: str = "localhost"
    rabbitmq_port: int = 5672
    rabbitmq_user: str = "guest"
    rabbitmq_password: str = "guest"
    rabbitmq_vhost: str = "sotset"

    @property
    def rabbitmq_url(self) -> str:
        return (
            f"amqp://{self.rabbitmq_user}:{self.rabbitmq_password}"
            f"@{self.rabbitmq_host}:{self.rabbitmq_port}/{self.rabbitmq_vhost}"
        )

    # Search
    search_engine: str = "meilisearch"
    meilisearch_host: str = "http://localhost:7700"
    meilisearch_key: str = ""
    elasticsearch_host: str = "http://localhost:9200"

    # JWT
    jwt_secret: str = "change-me"
    jwt_algorithm: str = "HS256"
    jwt_access_token_expire_minutes: int = 30
    jwt_refresh_token_expire_days: int = 30

    # Media
    media_root: str = "/data/media"
    media_max_upload_size_mb: int = 100
    thumbnail_sizes: str = "150,300,600"

    # Email
    smtp_host: str = "localhost"
    smtp_port: int = 587
    smtp_user: str = ""
    smtp_password: str = ""
    smtp_from: str = "noreply@localhost"
    smtp_tls: bool = True

    # Admin
    admin_email: str = "admin@localhost"
    admin_password: str = "change-me"

    # Rate limiting
    rate_limit_per_minute: int = 60
    rate_limit_per_hour: int = 1000

    # Backup
    backup_enabled: bool = True
    backup_schedule: str = "0 3 * * *"
    backup_retention_days: int = 30
    backup_path: str = "/data/backups"

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


settings = Settings()

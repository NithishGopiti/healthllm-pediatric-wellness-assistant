from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from healthllm_settings import healthllm_settings

DATABASE_URL = (
    f"mysql+pymysql://{healthllm_settings.MYSQL_USER}:"
    f"{healthllm_settings.MYSQL_PASSWORD}@"
    f"{healthllm_settings.MYSQL_HOST}:"
    f"{healthllm_settings.MYSQL_PORT}/"
    f"{healthllm_settings.MYSQL_DATABASE}"
)

health_engine = create_engine(
    DATABASE_URL,
    pool_size=20,
    max_overflow=40,
    pool_pre_ping=True
)

HealthSession = sessionmaker(
    bind=health_engine,
    autocommit=False,
    autoflush=False
)

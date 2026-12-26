
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL


def load_db_config():

    env_path = Path(__file__).resolve().parent / ".env"
    load_dotenv(env_path)

    required = [
        "DB_HOST",
        "DB_PORT",
        "DB_NAME",
        "DB_USER",
        "DB_PASSWORD"
    ]

    config = {
        key: os.getenv(key)
        for key in required
    }

    missing = [
        key for key, value in config.items()
        if not value
    ]

    if missing:
        raise ValueError(
            f"Missing database settings: {', '.join(missing)}"
        )

    config["DB_PORT"] = int(config["DB_PORT"])

    return config


def get_db_config():

    config = load_db_config()

    return {
        "host": config["DB_HOST"],
        "port": config["DB_PORT"],
        "dbname": config["DB_NAME"],
        "user": config["DB_USER"],
        "password": config["DB_PASSWORD"]
    }


def get_engine():

    config = load_db_config()

    database_url = URL.create(
        "postgresql+psycopg",
        username=config["DB_USER"],
        password=config["DB_PASSWORD"],
        host=config["DB_HOST"],
        port=config["DB_PORT"],
        database=config["DB_NAME"]
    )

    return create_engine(
        database_url,
        pool_pre_ping=True
    )

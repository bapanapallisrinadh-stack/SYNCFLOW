
import os
from pathlib import Path

import psycopg2
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


def get_config(key):
    """Read Streamlit Cloud Secrets first, then local environment."""
    try:
        import streamlit as st
        value = st.secrets.get(key)
        if value is not None and str(value).strip():
            return str(value).strip()
    except Exception:
        pass

    value = os.getenv(key)
    if value is not None and value.strip():
        return value.strip()

    return None


def get_db_connection():
    required_variables = [
        "DB_HOST",
        "DB_PORT",
        "DB_NAME",
        "DB_USER",
        "DB_PASSWORD",
    ]

    config = {key: get_config(key) for key in required_variables}

    missing = [
        key for key, value in config.items()
        if not value
    ]

    if missing:
        print("Missing database settings:", missing)
        return None

    try:
        connection = psycopg2.connect(
            host=config["DB_HOST"],
            port=int(config["DB_PORT"]),
            dbname=config["DB_NAME"],
            user=config["DB_USER"],
            password=config["DB_PASSWORD"],
            sslmode=get_config("DB_SSLMODE") or "require",
            connect_timeout=15,
        )

        print("PostgreSQL connected successfully!")
        return connection

    except (psycopg2.Error, ValueError) as error:
        print("PostgreSQL connection failed:", error)
        return None


import os
from pathlib import Path

import psycopg2
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env", override=True)


def get_config(key):
    value = os.getenv(key)

    if value:
        return value

    try:
        import streamlit as st
        return st.secrets.get(key)
    except Exception:
        return None


def get_db_connection():
    required_variables = [
        "DB_HOST",
        "DB_PORT",
        "DB_NAME",
        "DB_USER",
        "DB_PASSWORD"
    ]

    config = {
        key: get_config(key)
        for key in required_variables
    }

    missing = [
        key for key, value in config.items()
        if not value
    ]

    if missing:
        print("Missing database settings:", missing)
        return None

    # Safe diagnostic messages
    print("Checking database configuration...")
    print("DB_HOST available:", bool(config["DB_HOST"]))
    print("DB_PORT available:", bool(config["DB_PORT"]))
    print("DB_NAME available:", bool(config["DB_NAME"]))
    print("DB_USER available:", bool(config["DB_USER"]))
    print("DB_PASSWORD available:", bool(config["DB_PASSWORD"]))
    print("DB_SSLMODE:", get_config("DB_SSLMODE") or "require")

    try:
        connection = psycopg2.connect(
            host=config["DB_HOST"],
            port=int(config["DB_PORT"]),
            database=config["DB_NAME"],
            user=config["DB_USER"],
            password=config["DB_PASSWORD"],
            sslmode=get_config("DB_SSLMODE") or "require",
            connect_timeout=10
        )

        print("PostgreSQL connected successfully!")
        return connection

    except (psycopg2.Error, ValueError) as error:
        print("Database connection failed!")
        print("Error:", error)
        return None

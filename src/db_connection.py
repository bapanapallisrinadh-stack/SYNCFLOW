
import os
import psycopg2

from dotenv import load_dotenv
from pathlib import Path


# Find project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables
load_dotenv(BASE_DIR / ".env", override=True)



def get_db_connection():

    try:
        connection = psycopg2.connect(
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT"),
            database=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD")
        )

        print("PostgreSQL connected successfully!")

        return connection

    except psycopg2.Error as error:

        print("Database connection failed!")
        print("Error:", error)

        return None

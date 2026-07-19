"""Example: create the `users` table.

Use this file as a template for new "create table" scripts — copy it,
rename it, and change TABLE_NAME / CREATE_TABLE_SQL.

Run after the database container is up:
    python scripts/example_create_users_table.py
"""
from db_connection import get_connection

TABLE_NAME = "users"

CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(255) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    role VARCHAR(20) NOT NULL DEFAULT 'user',
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
"""


def main():
    conn = get_connection()
    try:
        with conn:
            with conn.cursor() as cur:
                cur.execute(CREATE_TABLE_SQL)
        print(f"Table '{TABLE_NAME}' created (or already exists).")
    finally:
        conn.close()


if __name__ == "__main__":
    main()

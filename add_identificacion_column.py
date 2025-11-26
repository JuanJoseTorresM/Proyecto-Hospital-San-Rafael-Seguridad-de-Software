#!/usr/bin/env python
"""Add `identificacion` column to `users` table if missing.

Usage:
  .venv\Scripts\python add_identificacion_column.py

This script reads `DATABASE_URL` from the environment (use your existing .env),
connects to the DB and runs `ALTER TABLE ... IF NOT EXISTS` plus a unique index.
Back up your database before running in production.
"""
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text


def main():
    load_dotenv()
    DATABASE_URL = os.getenv("DATABASE_URL")
    if not DATABASE_URL:
        print("DATABASE_URL not found in environment. Set it in .env and retry.")
        return

    engine = create_engine(DATABASE_URL, pool_pre_ping=True)

    alter_sql = "ALTER TABLE users ADD COLUMN IF NOT EXISTS identificacion VARCHAR(30);"
    idx_sql = "CREATE UNIQUE INDEX IF NOT EXISTS uq_users_identificacion ON users (identificacion);"

    print("Connecting to database...")
    with engine.begin() as conn:
        print("Running ALTER TABLE to add column (if not exists)...")
        conn.execute(text(alter_sql))
        print("Creating unique index (if not exists)...")
        conn.execute(text(idx_sql))

    print("Done. Column 'identificacion' added (if it didn't exist).")


if __name__ == "__main__":
    main()

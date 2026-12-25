import csv
import logging
import os
import getpass
import psycopg

from decimal import Decimal
from datetime import datetime
from uuid import UUID
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

INPUT_FILE = Path("data/transactions.csv")

def extract_and_transform():
    records = []

    with INPUT_FILE.open(newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            source_id = UUID(row["source_transaction_id"])
            account_id = int(row["account_id"])
            amount = Decimal(row["amount"])
            status = row["status"]
            created_at = datetime.fromisoformat(
                row["created_at"]
            )

            if account_id <= 0:
                raise ValueError("Invalid account ID")

            if not amount.is_finite() or amount <= 0:
                raise ValueError("Invalid amount")

            if status not in (
                "COMPLETED", "PENDING", "FAILED"
            ):
                raise ValueError("Invalid status")

            if created_at.tzinfo is None:
                raise ValueError("Timestamp requires timezone")

            records.append((
                source_id,
                account_id,
                amount,
                status,
                created_at
            ))

    return records

def load(records):
    password = os.getenv("DB_PASSWORD") or getpass.getpass(
        "PostgreSQL password: "
    )

    with psycopg.connect(
        host="127.0.0.1",
        port=5433,
        dbname="transactions_db",
        user="sre_admin",
        password=password,
        connect_timeout=5
    ) as conn:

        with conn.cursor() as cur:
            cur.executemany("""
                INSERT INTO transactions (
                    source_transaction_id,
                    account_id,
                    amount,
                    status,
                    created_at
                )
                VALUES (%s, %s, %s, %s, %s)
                ON CONFLICT (source_transaction_id)
                DO NOTHING;
            """, records)

            inserted = cur.rowcount

    return inserted

def main():
    try:
        logging.info("ETL pipeline started")

        records = extract_and_transform()

        logging.info(
            "Extracted and validated: %s",
            len(records)
        )

        inserted = load(records)

        logging.info("Inserted: %s", inserted)
        logging.info(
            "Duplicates skipped: %s",
            len(records) - inserted
        )

        logging.info("ETL pipeline completed")
        return 0

    except Exception as error:
        logging.error("ETL pipeline failed: %s", error)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

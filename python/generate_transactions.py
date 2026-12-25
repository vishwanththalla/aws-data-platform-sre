import csv
import random
import uuid
import logging
from datetime import datetime, timezone
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

OUTPUT_FILE = Path("data/transactions.csv")
TOTAL_RECORDS = 1000

def main():
    OUTPUT_FILE.parent.mkdir(exist_ok=True)

    if OUTPUT_FILE.exists():
        logging.error("CSV already exists. Keeping existing batch.")
        return 1

    with OUTPUT_FILE.open("x", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "source_transaction_id",
            "account_id",
            "amount",
            "status",
            "created_at"
        ])

        for _ in range(TOTAL_RECORDS):
            writer.writerow([
                str(uuid.uuid4()),
                random.randint(1000, 9999),
                f"{random.randint(100, 1000000) / 100:.2f}",
                random.choice([
                    "COMPLETED",
                    "PENDING",
                    "FAILED"
                ]),
                datetime.now(timezone.utc).isoformat()
            ])

    logging.info(
        "Generated %s transactions in %s",
        TOTAL_RECORDS,
        OUTPUT_FILE
    )
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

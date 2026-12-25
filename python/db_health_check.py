import psycopg
import logging
import os
import getpass

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

def main():
    password = os.getenv("DB_PASSWORD") or getpass.getpass(
        "PostgreSQL password: "
    )

    try:
        with psycopg.connect(
            host="127.0.0.1",
            port=5433,
            dbname="transactions_db",
            user="sre_admin",
            password=password,
            connect_timeout=5
        ) as conn:

            logging.info("Database connection successful")

            with conn.cursor() as cur:

                cur.execute("SELECT version();")
                logging.info("Version: %s", cur.fetchone()[0])

                cur.execute("SELECT COUNT(*) FROM transactions;")
                logging.info("Total records: %s", cur.fetchone()[0])

                cur.execute("""
                    SELECT pg_size_pretty(
                        pg_database_size(current_database())
                    );
                """)
                logging.info("Database size: %s", cur.fetchone()[0])

        return 0

    except psycopg.Error as error:
        logging.error("Database health check failed: %s", error)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

from datetime import datetime, timedelta, timezone
import csv
import hashlib
import json
import logging
import time

from datetime import datetime, timedelta, timezone
from pathlib import Path

import duckdb
from zoneinfo import ZoneInfo

BASE_DIR = Path(__file__).resolve().parent

SOURCE_FILE = BASE_DIR / "source" / "transactions_batch.csv"
DATABASE_FILE = BASE_DIR / "retail.duckdb"

DLQ_DIR = BASE_DIR / "dead_letter"
CHECKPOINT_DIR = BASE_DIR / "checkpoints"
LOG_DIR = BASE_DIR / "logs"

CHECKPOINT_FILE = CHECKPOINT_DIR / "last_successful.json"

EXPECTED_COLUMNS = {
    "order_id": str,
    "customer_id": int,
    "order_date": str,
    "product_category": str,
    "amount": float,
    "quantity": int,
    "status": str,
}

for directory in [DLQ_DIR, CHECKPOINT_DIR, LOG_DIR]:
    directory.mkdir(parents=True, exist_ok=True)


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[
        logging.FileHandler(
            LOG_DIR / "ingestion.log",
            encoding="utf-8"
        ),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


class ValidationError(Exception):
    pass


def read_with_retry(file_path, max_retries=3):
    """
    Initial attempt + maximum 3 retries.

    Retry delays:
    2 seconds
    4 seconds
    8 seconds
    """

    for attempt in range(max_retries + 1):

        try:
            with open(file_path, "r", encoding="utf-8-sig", newline="") as f:
                reader = csv.DictReader(f)
                columns = reader.fieldnames
                rows = list(reader)

            logger.info("Source read successful")
            return columns, rows

        except OSError as error:

            if attempt == max_retries:
                logger.error(
                    "Source read failed after %s retries: %s",
                    max_retries,
                    error
                )
                raise IOError(
                    "Source unavailable after maximum retries"
                ) from error

            delay = 2 ** (attempt + 1)

            logger.warning(
                "Retry attempt %s in %s seconds: %s",
                attempt + 1,
                delay,
                error
            )

            time.sleep(delay)


def validate_schema(columns, rows):

    if columns is None:
        raise ValidationError("Missing CSV header")

    if set(columns) != set(EXPECTED_COLUMNS):
        raise ValidationError(
            "Schema mismatch. "
            f"Expected: {list(EXPECTED_COLUMNS)}; "
            f"Received: {columns}"
        )

    for row_number, row in enumerate(rows, start=2):

        try:
            # Null order_id is handled by the row-level DLQ.
            int(row["customer_id"])
            datetime.fromisoformat(row["order_date"])
            float(row["amount"])
            int(row["quantity"])

        except (ValueError, TypeError, KeyError) as error:
            raise ValidationError(
                f"Invalid column type at CSV row {row_number}: {error}"
            ) from error

    logger.info("Schema and type validation passed")


def validate_volume(rows):

    count = len(rows)

    if count == 0:
        raise ValidationError("Empty batch rejected")

    if count > 10000:
        raise ValidationError(
            "Batch rejected: more than 10000 rows"
        )

    if count > 5000:
        logger.warning(
            "Large batch detected: %s rows",
            count
        )

    logger.info("Volume validation passed: %s rows", count)


def validate_freshness(rows):

    latest_date = max(
        datetime.fromisoformat(row["order_date"]).date()
        for row in rows
    )

   # current_date = datetime.now(timezone.utc).date()
    current_date = datetime.now(
    ZoneInfo("Asia/Kolkata")
).date()

    if latest_date < current_date - timedelta(days=7):
        raise ValidationError(
            f"Stale batch rejected. Latest date: {latest_date}"
        )

    if latest_date > current_date:
        raise ValidationError(
            f"Future-dated batch rejected: {latest_date}"
        )

    logger.info("Freshness validation passed")


def validate_row(row):

    if not row["order_id"] or not row["order_id"].strip():
        return "null order_id"

    if float(row["amount"]) < -10000:
        return "amount below -10000"

    return None


def write_dead_letter(rejected_rows):

    if not rejected_rows:
        return None

    timestamp = datetime.now(timezone.utc).strftime(
        "%Y%m%d_%H%M%S_%f"
    )

    path = DLQ_DIR / f"rejected_{timestamp}.csv"

    with open(path, "w", newline="", encoding="utf-8") as f:

        writer = csv.DictWriter(
            f,
            fieldnames=[
                "original_row",
                "rejection_reason",
                "rejected_at"
            ]
        )

        writer.writeheader()
        writer.writerows(rejected_rows)

    logger.warning(
        "Dead-letter queue created: %s records",
        len(rejected_rows)
    )

    return path


def get_source_hash(file_path):

    md5 = hashlib.md5()

    with open(file_path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            md5.update(chunk)

    return md5.hexdigest()


def load_to_duckdb(valid_rows, batch_id):

    con = duckdb.connect(str(DATABASE_FILE))

    try:
        con.execute("""
            CREATE TABLE IF NOT EXISTS bronze_transactions (
                order_id VARCHAR,
                customer_id INTEGER,
                order_date DATE,
                product_category VARCHAR,
                amount DOUBLE,
                quantity INTEGER,
                status VARCHAR,
                batch_id VARCHAR
            )
        """)

        con.execute("""
            CREATE TABLE IF NOT EXISTS processed_batches (
                batch_id VARCHAR PRIMARY KEY
            )
        """)

        con.execute("BEGIN TRANSACTION")

        existing = con.execute(
            "SELECT COUNT(*) FROM processed_batches WHERE batch_id = ?",
            [batch_id]
        ).fetchone()[0]

        if existing:
            con.execute("ROLLBACK")
            logger.info("Batch already processed: %s", batch_id)
            return False

        for row in valid_rows:

            con.execute("""
                INSERT INTO bronze_transactions
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, [
                row["order_id"],
                int(row["customer_id"]),
                row["order_date"],
                row["product_category"],
                float(row["amount"]),
                int(row["quantity"]),
                row["status"],
                batch_id
            ])

        con.execute(
            "INSERT INTO processed_batches VALUES (?)",
            [batch_id]
        )

        con.execute("COMMIT")

        logger.info(
            "Loaded %s valid rows into bronze",
            len(valid_rows)
        )

        return True

    except Exception:
        con.execute("ROLLBACK")
        raise

    finally:
        con.close()


def write_checkpoint(batch_id, row_count, source_hash):

    checkpoint = {
        "batch_id": batch_id,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "row_count": row_count,
        "source_file_hash": source_hash
    }

    temporary = CHECKPOINT_FILE.with_suffix(".tmp")

    temporary.write_text(
        json.dumps(checkpoint, indent=4),
        encoding="utf-8"
    )

    temporary.replace(CHECKPOINT_FILE)

    logger.info("Checkpoint written: %s", CHECKPOINT_FILE)


def ingest():

    logger.info("Batch ingestion started")

    columns, rows = read_with_retry(SOURCE_FILE)

    # Batch-level validation happens before persistence.
    validate_schema(columns, rows)
    validate_volume(rows)
    validate_freshness(rows)

    source_hash = get_source_hash(SOURCE_FILE)
    batch_id = source_hash

    valid_rows = []
    rejected_rows = []

    for row in rows:

        reason = validate_row(row)

        if reason:

            rejected_rows.append({
                "original_row": json.dumps(row),
                "rejection_reason": reason,
                "rejected_at": datetime.now(
                    timezone.utc
                ).isoformat()
            })

        else:
            valid_rows.append(row)

    # Write rejected records before attempting the bronze load.
    write_dead_letter(rejected_rows)

    # Commit the valid records atomically.
    loaded = load_to_duckdb(valid_rows, batch_id)

    if loaded:
        write_checkpoint(
            batch_id=batch_id,
            row_count=len(valid_rows),
            source_hash=source_hash
        )

    logger.info(
        "Batch completed. Valid=%s Rejected=%s NewLoad=%s",
        len(valid_rows),
        len(rejected_rows),
        loaded
    )


def main():
    ingest()


if __name__ == "__main__":
    main()
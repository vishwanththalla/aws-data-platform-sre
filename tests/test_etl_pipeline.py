import csv
import pytest

from decimal import Decimal
from datetime import datetime
from uuid import UUID

from python import etl_pipeline


VALID_ROW = {
    "source_transaction_id":
        "12345678-1234-5678-1234-567812345678",
    "account_id": "1001",
    "amount": "250.50",
    "status": "COMPLETED",
    "created_at": "2026-12-23T12:00:00+00:00"
}


def prepare_csv(tmp_path, monkeypatch, **changes):
    row = VALID_ROW.copy()
    row.update(changes)

    csv_file = tmp_path / "transactions.csv"

    with csv_file.open("w", newline="") as file:
        writer = csv.DictWriter(
            file, fieldnames=list(row.keys())
        )
        writer.writeheader()
        writer.writerow(row)

    monkeypatch.setattr(
        etl_pipeline, "INPUT_FILE", csv_file
    )


def test_valid_transaction(tmp_path, monkeypatch):
    prepare_csv(tmp_path, monkeypatch)

    records = etl_pipeline.extract_and_transform()

    assert len(records) == 1
    assert records[0][0] == UUID(
        VALID_ROW["source_transaction_id"]
    )
    assert records[0][1] == 1001
    assert records[0][2] == Decimal("250.50")
    assert records[0][3] == "COMPLETED"
    assert records[0][4] == datetime.fromisoformat(
        VALID_ROW["created_at"]
    )


@pytest.mark.parametrize("amount", ["-100", "0", "NaN"])
def test_invalid_amount(tmp_path, monkeypatch, amount):
    prepare_csv(tmp_path, monkeypatch, amount=amount)

    with pytest.raises(ValueError, match="Invalid amount"):
        etl_pipeline.extract_and_transform()


def test_invalid_status(tmp_path, monkeypatch):
    prepare_csv(tmp_path, monkeypatch, status="UNKNOWN")

    with pytest.raises(ValueError, match="Invalid status"):
        etl_pipeline.extract_and_transform()


def test_invalid_account(tmp_path, monkeypatch):
    prepare_csv(tmp_path, monkeypatch, account_id="0")

    with pytest.raises(ValueError, match="Invalid account ID"):
        etl_pipeline.extract_and_transform()


def test_invalid_uuid(tmp_path, monkeypatch):
    prepare_csv(
        tmp_path, monkeypatch,
        source_transaction_id="invalid"
    )

    with pytest.raises(ValueError):
        etl_pipeline.extract_and_transform()


def test_invalid_timestamp(tmp_path, monkeypatch):
    prepare_csv(
        tmp_path, monkeypatch,
        created_at="invalid"
    )

    with pytest.raises(ValueError):
        etl_pipeline.extract_and_transform()


def test_missing_timezone(tmp_path, monkeypatch):
    prepare_csv(
        tmp_path, monkeypatch,
        created_at="2026-12-23T12:00:00"
    )

    with pytest.raises(ValueError, match="Timestamp requires timezone"):
        etl_pipeline.extract_and_transform()

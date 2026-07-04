#!/usr/bin/env python3
"""Convert MEDIS HOT master (Shift_JIS) to UTF-8 CSV + SQLite for browsing."""

from __future__ import annotations

import csv
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC_DIR = ROOT / "h20260430"
OUT_DIR = ROOT / "browse"

DATASETS = [
    ("MEDIS20260430.TXT", "hot13", "MEDIS20260430_utf8.csv"),
    ("MEDIS20260430_HOT9.TXT", "hot9", "MEDIS20260430_HOT9_utf8.csv"),
]

COLUMNS = [
    "hot13",
    "hot7",
    "company_no",
    "dispense_no",
    "logistics_no",
    "jan_code",
    "yakka_code",
    "yj_code",
    "receipt_code_1",
    "receipt_code_2",
    "official_name",
    "brand_name",
    "receipt_drug_name",
    "spec_unit",
    "package_form",
    "package_count",
    "package_count_unit",
    "total_amount",
    "total_amount_unit",
    "category",
    "manufacturer",
    "seller",
    "update_type",
    "update_date",
]


def convert_txt_to_csv(src: Path, dst: Path) -> int:
    dst.parent.mkdir(parents=True, exist_ok=True)
    row_count = 0
    with src.open("r", encoding="shift_jis", errors="replace", newline="") as fin, dst.open(
        "w", encoding="utf-8", newline=""
    ) as fout:
        reader = csv.reader(fin)
        writer = csv.writer(fout)
        header = next(reader)
        if len(header) != len(COLUMNS):
            raise ValueError(f"Unexpected column count in {src}: {len(header)}")
        writer.writerow(COLUMNS)
        for row in reader:
            writer.writerow(row)
            row_count += 1
    return row_count


def build_sqlite(csv_files: list[tuple[str, Path]]) -> Path:
    db_path = OUT_DIR / "hot_master.db"
    if db_path.exists():
        db_path.unlink()

    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA journal_mode=OFF")
    conn.execute("PRAGMA synchronous=OFF")

    for table, csv_path in csv_files:
        conn.execute(
            f"""
            CREATE TABLE {table} (
                hot13 TEXT,
                hot7 TEXT,
                company_no TEXT,
                dispense_no TEXT,
                logistics_no TEXT,
                jan_code TEXT,
                yakka_code TEXT,
                yj_code TEXT,
                receipt_code_1 TEXT,
                receipt_code_2 TEXT,
                official_name TEXT,
                brand_name TEXT,
                receipt_drug_name TEXT,
                spec_unit TEXT,
                package_form TEXT,
                package_count TEXT,
                package_count_unit TEXT,
                total_amount TEXT,
                total_amount_unit TEXT,
                category TEXT,
                manufacturer TEXT,
                seller TEXT,
                update_type TEXT,
                update_date TEXT
            )
            """
        )
        with csv_path.open("r", encoding="utf-8", newline="") as f:
            reader = csv.reader(f)
            next(reader)  # skip header
            placeholders = ",".join("?" * len(COLUMNS))
            conn.executemany(
                f"INSERT INTO {table} VALUES ({placeholders})",
                reader,
            )
        conn.execute(f"CREATE INDEX idx_{table}_yj ON {table}(yj_code)")
        conn.execute(f"CREATE INDEX idx_{table}_receipt ON {table}(receipt_code_1)")
        conn.execute(f"CREATE INDEX idx_{table}_brand ON {table}(brand_name)")
        conn.execute(f"CREATE INDEX idx_{table}_hot7 ON {table}(hot7)")

    conn.commit()
    conn.close()
    return db_path


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    csv_outputs: list[tuple[str, Path]] = []

    for src_name, table, csv_name in DATASETS:
        src = SRC_DIR / src_name
        if not src.exists():
            raise FileNotFoundError(f"Missing source file: {src}")
        dst = OUT_DIR / csv_name
        print(f"Converting {src_name} ...")
        n = convert_txt_to_csv(src, dst)
        print(f"  -> {dst.name}: {n:,} rows")
        csv_outputs.append((table, dst))

    print("Building SQLite database ...")
    db = build_sqlite(csv_outputs)
    print(f"  -> {db.name} ({db.stat().st_size / 1_048_576:.1f} MB)")
    print("Done.")


if __name__ == "__main__":
    main()

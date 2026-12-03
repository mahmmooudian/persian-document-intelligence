
from pathlib import Path

import argparse
import json
import sqlite3
import sys
import time

from scripts.export_raw import export_corpus

from src.pdi.storage.sqlite_store import SQLiteStore


ROOT = Path(__file__).resolve().parent


def execute_query(database_path, query_path):

    sql = query_path.read_text(
        encoding="utf-8"
    )

    connection = sqlite3.connect(
        database_path
    )

    connection.row_factory = sqlite3.Row

    try:

        return [
            dict(row)
            for row in connection.execute(sql)
        ]

    finally:

        connection.close()


def main():

    if hasattr(sys.stdout, "reconfigure"):

        sys.stdout.reconfigure(
            encoding="utf-8"
        )

    parser = argparse.ArgumentParser(
        description=(
            "Persian Document Intelligence Pipeline"
        )
    )

    parser.add_argument(
        "corpus",
        type=Path,
        help="Directory containing source documents."
    )

    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "outputs"
    )

    args = parser.parse_args()

    if not args.corpus.is_dir():

        parser.error(
            f"Corpus directory not found: {args.corpus}"
        )

    started = time.perf_counter()

    raw_directory = args.output / "raw"

    structured_directory = (
        args.output / "structured"
    )

    reports_directory = (
        args.output / "reports"
    )

    reports_directory.mkdir(
        parents=True,
        exist_ok=True
    )

    database_path = (
        structured_directory
        / "intelligence.sqlite"
    )

    print("=" * 70)
    print("PERSIAN DOCUMENT INTELLIGENCE")
    print("=" * 70)

    # Stage 1: source documents -> raw JSON.
    manifest = export_corpus(
        args.corpus,
        raw_directory
    )

    # Stage 2: persisted raw JSON -> SQLite.
    print("\nBUILDING SQLITE DATABASE")

    database = SQLiteStore(
        database_path
    )

    database_report = database.build(
        raw_directory
    )

    for table, count in database_report[
        "counts"
    ].items():

        print(f"{table}: {count}")

    print(
        "Database integrity:",
        database_report["integrity"]
    )

    print(
        "Foreign key violations:",
        database_report[
            "foreign_key_violations"
        ]
    )

    # Stage 3: execute required SQL queries.
    multi_organisation = execute_query(
        database_path,
        ROOT / "queries"
        / "multi_organisation_people.sql"
    )

    multiple_positions = execute_query(
        database_path,
        ROOT / "queries"
        / "multiple_board_positions.sql"
    )

    report = {
        "documents": manifest["document_count"],
        "document_statuses": manifest["status_counts"],
        "raw_entities": manifest["total_entities"],
        "raw_relationships": (
            manifest["total_relationships"]
        ),
        "database": database_report,
        "multi_organisation_people": multi_organisation,
        "multiple_board_positions": multiple_positions,
        "elapsed_seconds": round(
            time.perf_counter() - started,
            3
        )
    }

    report_path = (
        reports_directory
        / "pipeline_report.json"
    )

    report_path.write_text(
        json.dumps(
            report,
            ensure_ascii=False,
            indent=2
        ),
        encoding="utf-8"
    )

    print("\nPEOPLE CONNECTED TO MULTIPLE ORGANISATIONS")
    print("=" * 70)

    for row in multi_organisation:

        print(
            row["person_name"],
            "| Organisations:",
            row["organisation_count"],
            "|",
            row["organisations"]
        )

    print("\nPEOPLE WITH POSITIONS IN MULTIPLE COMPANIES")
    print("=" * 70)

    for row in multiple_positions:

        print(
            row["person_name"],
            "| Companies:",
            row["company_count"],
            "|",
            row["companies"]
        )

    print("\nPIPELINE COMPLETED")
    print("=" * 70)

    print("Documents:", report["documents"])
    print("Raw entities:", report["raw_entities"])

    print(
        "Raw relationships:",
        report["raw_relationships"]
    )

    print("Database:", database_path)
    print("Report:", report_path)

    print(
        "Elapsed seconds:",
        report["elapsed_seconds"]
    )


if __name__ == "__main__":

    main()

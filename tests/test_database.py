
from pathlib import Path
from contextlib import closing

import sqlite3

import pytest

from src.pdi.parsers.registry import ParserRegistry
from src.pdi.extraction.relationship_extractor import (
    RelationshipExtractor,
)
from src.pdi.storage.json_store import RawJSONStore
from src.pdi.storage.sqlite_store import SQLiteStore
from src.pdi.resolution.entity_resolver import EntityResolver


ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def raw_directory(tmp_path_factory):

    directory = tmp_path_factory.mktemp("raw")

    store = RawJSONStore(directory)
    registry = ParserRegistry()
    extractor = RelationshipExtractor()

    payloads = []

    for document in registry.parse_directory(
        ROOT / "corpus"
    ):

        result = extractor.extract(document)

        store.save(document, result)

        payloads.append(
            store.load(document.file_name)
        )

    store.save_manifest(payloads)

    return directory


@pytest.fixture(scope="module")
def database(tmp_path_factory, raw_directory):

    directory = tmp_path_factory.mktemp("database")

    path = directory / "intelligence.sqlite"

    store = SQLiteStore(path)

    store.build(raw_directory)

    return path


def fetchall(database, sql, parameters=()):

    with closing(sqlite3.connect(database)) as connection:

        return connection.execute(
            sql,
            parameters
        ).fetchall()


def test_database_exists(database):

    assert database.is_file()


def test_database_integrity(database):

    assert fetchall(
        database,
        "PRAGMA integrity_check"
    ) == [("ok",)]


def test_foreign_key_integrity(database):

    assert fetchall(
        database,
        "PRAGMA foreign_key_check"
    ) == []


def test_document_count(database):

    assert fetchall(
        database,
        "SELECT COUNT(*) FROM documents"
    )[0][0] == 20


def test_partial_document_retained(database):

    assert fetchall(
        database,
        """
        SELECT status
        FROM documents
        WHERE file_name = 'doc_08.pdf'
        """
    ) == [("partial",)]


def test_raw_mention_preservation(
    database,
    raw_directory
):

    payloads = RawJSONStore(
        raw_directory
    ).load_all()

    expected = {
        entity["entity_id"]: entity["text"]
        for payload in payloads
        for entity in payload[
            "raw_extraction"
        ]["entities"]
    }

    actual = dict(
        fetchall(
            database,
            """
            SELECT mention_id, raw_text
            FROM raw_mentions
            """
        )
    )

    assert actual == expected


def test_raw_relationship_preservation(
    database,
    raw_directory
):

    payloads = RawJSONStore(
        raw_directory
    ).load_all()

    expected = {
        relation["relationship_id"]:
            relation["evidence_text"]
        for payload in payloads
        for relation in payload[
            "raw_extraction"
        ]["relationships"]
    }

    actual = dict(
        fetchall(
            database,
            """
            SELECT
                raw_relationship_id,
                evidence_text
            FROM raw_relationships
            """
        )
    )

    assert actual == expected


def test_organisation_identifier_uniqueness(database):

    duplicates = fetchall(
        database,
        """
        SELECT national_id
        FROM organisations
        WHERE national_id IS NOT NULL
        GROUP BY national_id
        HAVING COUNT(*) > 1
        """
    )

    assert duplicates == []


def test_person_identifier_uniqueness(database):

    duplicates = fetchall(
        database,
        """
        SELECT national_code
        FROM people
        WHERE national_code IS NOT NULL
        GROUP BY national_code
        HAVING COUNT(*) > 1
        """
    )

    assert duplicates == []


def test_company_alias_resolution(database):

    aliases = fetchall(
        database,
        """
        SELECT a.alias
        FROM aliases AS a
        JOIN organisations AS o
          ON a.canonical_id = o.organisation_id
        WHERE o.national_id = ?
        """,
        ("10101548510",)
    )

    actual = {
        row[0]
        for row in aliases
    }

    assert {
        "کارگزاری بورس آثل",
        "کارگزاری بورس اثل",
        "کارگزاری توسعه معاملات کیان"
    }.issubset(actual)


def test_cross_document_person_resolution(database):

    people = fetchall(
        database,
        """
        SELECT person_id, name
        FROM people
        WHERE national_code = ?
        """,
        ("0035385121",)
    )

    assert len(people) == 1

    assert people[0][1] == "منصور سلطانی"


def test_cross_company_positions(database):

    companies = fetchall(
        database,
        """
        SELECT DISTINCT o.national_id

        FROM people AS p

        JOIN relationships AS r
          ON r.source_id = p.person_id

        JOIN organisations AS o
          ON r.target_id = o.organisation_id

        WHERE p.national_code = ?
          AND r.relationship_type = 'holds_position'
        """,
        ("0035385121",)
    )

    assert {
        row[0]
        for row in companies
    } == {
        "14003835315",
        "10102835234"
    }


def test_required_sql_query(database):

    sql = (
        ROOT / "queries"
        / "multi_organisation_people.sql"
    ).read_text(encoding="utf-8")

    rows = fetchall(database, sql)

    assert rows

    assert all(
        row[2] > 1
        for row in rows
    )

    assert any(
        row[1] == "منصور سلطانی"
        and row[2] >= 2
        for row in rows
    )


def test_multiple_positions_query(database):

    sql = (
        ROOT / "queries"
        / "multiple_board_positions.sql"
    ).read_text(encoding="utf-8")

    rows = fetchall(database, sql)

    assert any(
        row[0] == "منصور سلطانی"
        and row[1] == 2
        for row in rows
    )


def test_every_resolved_relationship_has_evidence(
    database
):

    missing = fetchall(
        database,
        """
        SELECT r.relationship_id

        FROM relationships AS r

        LEFT JOIN relationship_evidence AS e
          ON e.relationship_id = r.relationship_id

        WHERE e.raw_relationship_id IS NULL
        """
    )

    assert missing == []


def test_leading_zero_preserved(database):

    rows = fetchall(
        database,
        """
        SELECT
            national_code,
            typeof(national_code)
        FROM people
        WHERE national_code = ?
        """,
        ("0035385121",)
    )

    assert rows == [
        ("0035385121", "text")
    ]


@pytest.mark.parametrize(
    "original, expected",
    [
        ("31/01/1402", "1402/01/31"),
        ("1403/05/13", "1403/05/13"),
        ("5/09/1392", "1392/09/05"),
        ("28/10/92", "1392/10/28"),
        ("1403/13/01", None),
        ("invalid", None),
    ]
)
def test_date_normalization(original, expected):

    assert EntityResolver.normalize_date(
        original
    ) == expected


def test_database_rebuild_idempotency(
    tmp_path,
    raw_directory
):

    path = tmp_path / "rebuild.sqlite"

    store = SQLiteStore(path)

    def snapshot():

        result = {}

        for table in SQLiteStore.TABLES:

            rows = fetchall(
                path,
                f"SELECT * FROM {table}"
            )

            result[table] = sorted(
                rows,
                key=repr
            )

        return result

    first = store.build(raw_directory)
    first_snapshot = snapshot()

    second = store.build(raw_directory)
    second_snapshot = snapshot()

    assert first["counts"] == second["counts"]

    assert first_snapshot == second_snapshot

    assert second["integrity"] == "ok"

    assert second["foreign_key_violations"] == 0


def test_sqlite_build_does_not_modify_raw_json(
    tmp_path,
    raw_directory
):

    before = {
        path.name: path.read_bytes()
        for path in raw_directory.glob("*.json")
    }

    SQLiteStore(
        tmp_path / "immutable.sqlite"
    ).build(raw_directory)

    after = {
        path.name: path.read_bytes()
        for path in raw_directory.glob("*.json")
    }

    assert before == after

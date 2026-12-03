
from pathlib import Path

import json
import os
import sqlite3
import tempfile

from .json_store import RawJSONStore

from ..resolution.entity_resolver import EntityResolver


SCHEMA = """
PRAGMA foreign_keys = ON;

CREATE TABLE documents (
    file_name TEXT PRIMARY KEY,
    file_hash TEXT NOT NULL,
    detected_format TEXT NOT NULL,
    status TEXT NOT NULL,
    warnings_json TEXT NOT NULL,
    errors_json TEXT NOT NULL
);

CREATE TABLE canonical_entities (
    canonical_id TEXT PRIMARY KEY,
    entity_type TEXT NOT NULL,
    name TEXT NOT NULL,
    identifier TEXT,
    mention_count INTEGER NOT NULL,
    resolution_methods_json TEXT NOT NULL
);

CREATE TABLE people (
    person_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    national_code TEXT UNIQUE,
    FOREIGN KEY (person_id)
        REFERENCES canonical_entities(canonical_id)
);

CREATE TABLE organisations (
    organisation_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    national_id TEXT UNIQUE,
    FOREIGN KEY (organisation_id)
        REFERENCES canonical_entities(canonical_id)
);

CREATE TABLE aliases (
    canonical_id TEXT NOT NULL,
    alias TEXT NOT NULL,
    PRIMARY KEY (canonical_id, alias),
    FOREIGN KEY (canonical_id)
        REFERENCES canonical_entities(canonical_id)
);

CREATE TABLE raw_mentions (
    mention_id TEXT PRIMARY KEY,
    entity_type TEXT NOT NULL,
    raw_text TEXT NOT NULL,
    readable_text TEXT NOT NULL,
    source_file TEXT NOT NULL,
    canonical_id TEXT,
    extraction_method TEXT NOT NULL,
    resolution_method TEXT,
    location_json TEXT NOT NULL,
    metadata_json TEXT NOT NULL,

    FOREIGN KEY (source_file)
        REFERENCES documents(file_name),

    FOREIGN KEY (canonical_id)
        REFERENCES canonical_entities(canonical_id)
);

CREATE TABLE raw_relationships (
    raw_relationship_id TEXT PRIMARY KEY,
    source_mention_id TEXT NOT NULL,
    target_mention_id TEXT NOT NULL,
    relationship_type TEXT NOT NULL,
    role TEXT,
    date_mention_id TEXT,
    evidence_text TEXT NOT NULL,
    source_file TEXT NOT NULL,
    location_json TEXT NOT NULL,
    metadata_json TEXT NOT NULL,

    FOREIGN KEY (source_mention_id)
        REFERENCES raw_mentions(mention_id),

    FOREIGN KEY (target_mention_id)
        REFERENCES raw_mentions(mention_id),

    FOREIGN KEY (date_mention_id)
        REFERENCES raw_mentions(mention_id),

    FOREIGN KEY (source_file)
        REFERENCES documents(file_name)
);

CREATE TABLE relationships (
    relationship_id TEXT PRIMARY KEY,
    source_id TEXT NOT NULL,
    target_id TEXT NOT NULL,
    relationship_type TEXT NOT NULL,
    role TEXT NOT NULL,
    date_raw TEXT,
    date_normalized TEXT,
    source_file TEXT NOT NULL,

    FOREIGN KEY (source_id)
        REFERENCES canonical_entities(canonical_id),

    FOREIGN KEY (target_id)
        REFERENCES canonical_entities(canonical_id),

    FOREIGN KEY (source_file)
        REFERENCES documents(file_name)
);

CREATE TABLE relationship_evidence (
    relationship_id TEXT NOT NULL,
    raw_relationship_id TEXT NOT NULL,

    PRIMARY KEY (
        relationship_id,
        raw_relationship_id
    ),

    FOREIGN KEY (relationship_id)
        REFERENCES relationships(relationship_id),

    FOREIGN KEY (raw_relationship_id)
        REFERENCES raw_relationships(raw_relationship_id)
);

CREATE TABLE resolution_warnings (
    warning_id INTEGER PRIMARY KEY,
    message TEXT NOT NULL
);

CREATE INDEX idx_mentions_type
    ON raw_mentions(entity_type);

CREATE INDEX idx_mentions_source
    ON raw_mentions(source_file);

CREATE INDEX idx_mentions_canonical
    ON raw_mentions(canonical_id);

CREATE INDEX idx_relationship_source
    ON relationships(source_id);

CREATE INDEX idx_relationship_target
    ON relationships(target_id);

CREATE INDEX idx_relationship_type
    ON relationships(relationship_type);

CREATE INDEX idx_relationship_date
    ON relationships(date_normalized);
"""


class SQLiteStore:
    """
    Build an independent SQLite database from raw JSON.

    A fresh database is assembled on every run and
    atomically replaces the previous successful output.
    """

    TABLES = (
        "documents",
        "canonical_entities",
        "people",
        "organisations",
        "aliases",
        "raw_mentions",
        "raw_relationships",
        "relationships",
        "relationship_evidence",
        "resolution_warnings",
    )

    def __init__(self, database_path):

        self.database_path = Path(database_path)

        self.database_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

    @staticmethod
    def encode(value):

        return json.dumps(
            value,
            ensure_ascii=False,
            sort_keys=True
        )

    def populate(
        self,
        connection,
        payloads,
        resolved
    ):

        for payload in payloads:

            parsed = payload["parsed_document"]

            result = payload["raw_extraction"]

            connection.execute(
                """
                INSERT INTO documents
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    payload["file_name"],
                    payload["file_hash"],
                    parsed["detected_format"],
                    result["status"],
                    self.encode(result["warnings"]),
                    self.encode(result["errors"])
                )
            )

        for entity in resolved["entities"]:

            canonical_id = entity["canonical_id"]

            connection.execute(
                """
                INSERT INTO canonical_entities
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    canonical_id,
                    entity["type"],
                    entity["name"],
                    entity["identifier"],
                    entity["mention_count"],
                    self.encode(
                        entity["resolution_methods"]
                    )
                )
            )

            if entity["type"] == "person":

                connection.execute(
                    """
                    INSERT INTO people
                    VALUES (?, ?, ?)
                    """,
                    (
                        canonical_id,
                        entity["name"],
                        entity["identifier"]
                    )
                )

            elif entity["type"] == "organisation":

                connection.execute(
                    """
                    INSERT INTO organisations
                    VALUES (?, ?, ?)
                    """,
                    (
                        canonical_id,
                        entity["name"],
                        entity["identifier"]
                    )
                )

            connection.executemany(
                """
                INSERT INTO aliases
                VALUES (?, ?)
                """,
                [
                    (canonical_id, alias)
                    for alias in entity["aliases"]
                ]
            )

        mapping = resolved["mention_mapping"]

        resolver = EntityResolver()

        for mention in resolved["mentions"]:

            resolution = mapping.get(
                mention["entity_id"],
                {}
            )

            connection.execute(
                """
                INSERT INTO raw_mentions
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    mention["entity_id"],
                    mention["type"],
                    mention["text"],
                    resolver.readable(mention),
                    mention["source_file"],
                    resolution.get("canonical_id"),
                    mention["extraction_method"],
                    resolution.get("resolution_method"),
                    self.encode(mention["location"]),
                    self.encode(
                        mention.get("metadata", {})
                    )
                )
            )

        for relation in resolved["raw_relationships"]:

            connection.execute(
                """
                INSERT INTO raw_relationships
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    relation["relationship_id"],
                    relation["source_entity_id"],
                    relation["target_entity_id"],
                    relation["relationship_type"],
                    relation.get("role"),
                    relation.get("date_entity_id"),
                    relation["evidence_text"],
                    relation["source_file"],
                    self.encode(relation["location"]),
                    self.encode(
                        relation.get("metadata", {})
                    )
                )
            )

        for relation in resolved["relationships"]:

            connection.execute(
                """
                INSERT INTO relationships
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    relation["relationship_id"],
                    relation["source_id"],
                    relation["target_id"],
                    relation["relationship_type"],
                    relation["role"],
                    relation["date_raw"],
                    relation["date_normalized"],
                    relation["source_file"]
                )
            )

        for evidence in resolved[
            "relationship_evidence"
        ]:

            connection.execute(
                """
                INSERT INTO relationship_evidence
                VALUES (?, ?)
                """,
                (
                    evidence["relationship_id"],
                    evidence["raw_relationship_id"]
                )
            )

        connection.executemany(
            """
            INSERT INTO resolution_warnings(message)
            VALUES (?)
            """,
            [
                (message,)
                for message in resolved["warnings"]
            ]
        )

    def build(self, raw_directory):

        store = RawJSONStore(raw_directory)

        payloads = store.load_all()

        resolver = EntityResolver()

        resolved = resolver.resolve(payloads)

        descriptor, filename = tempfile.mkstemp(
            suffix=".sqlite",
            dir=self.database_path.parent
        )

        os.close(descriptor)

        temporary_path = Path(filename)

        connection = None

        try:

            connection = sqlite3.connect(
                temporary_path
            )

            connection.executescript(SCHEMA)

            with connection:

                self.populate(
                    connection,
                    payloads,
                    resolved
                )

            violations = connection.execute(
                "PRAGMA foreign_key_check"
            ).fetchall()

            if violations:

                raise RuntimeError(
                    f"Foreign key violations: {violations}"
                )

            integrity = connection.execute(
                "PRAGMA integrity_check"
            ).fetchone()[0]

            if integrity != "ok":

                raise RuntimeError(
                    f"Integrity check failed: {integrity}"
                )

            counts = {
                table: connection.execute(
                    f"SELECT COUNT(*) FROM {table}"
                ).fetchone()[0]
                for table in self.TABLES
            }

            connection.close()

            connection = None

            os.replace(
                temporary_path,
                self.database_path
            )

            return {
                "database": str(self.database_path),
                "integrity": integrity,
                "foreign_key_violations": 0,
                "counts": counts
            }

        finally:

            if connection is not None:

                connection.close()

            if temporary_path.exists():

                temporary_path.unlink()

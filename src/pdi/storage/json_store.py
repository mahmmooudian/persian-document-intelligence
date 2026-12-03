
from pathlib import Path
from collections import Counter
import json
import os
import tempfile

from ..models import ParsedDocument
from ..extraction.models import ExtractionResult


class RawJSONStore:
    """
    Persist original document evidence and raw extractions.

    Entity resolution and database normalization are
    deliberately excluded from this storage layer.
    """

    SCHEMA_VERSION = "1.0"

    def __init__(
        self,
        output_directory: str | Path
    ):

        self.output_directory = Path(output_directory)

        self.output_directory.mkdir(
            parents=True,
            exist_ok=True
        )

    @staticmethod
    def write_json(
        path: Path,
        payload: dict
    ) -> None:

        path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        temporary_path = None

        try:

            with tempfile.NamedTemporaryFile(
                mode="w",
                encoding="utf-8",
                dir=path.parent,
                suffix=".tmp",
                delete=False
            ) as temporary_file:

                temporary_path = Path(
                    temporary_file.name
                )

                json.dump(
                    payload,
                    temporary_file,
                    ensure_ascii=False,
                    indent=2,
                    allow_nan=False
                )

                temporary_file.write("\n")

            os.replace(
                temporary_path,
                path
            )

        finally:

            if (
                temporary_path is not None
                and temporary_path.exists()
            ):

                temporary_path.unlink()

    def document_path(
        self,
        file_name: str
    ) -> Path:

        if Path(file_name).name != file_name:

            raise ValueError(
                "Invalid document filename."
            )

        return self.output_directory / (
            f"{file_name}.json"
        )

    def save(
        self,
        document: ParsedDocument,
        result: ExtractionResult
    ) -> Path:

        if document.file_name != result.file_name:

            raise ValueError(
                "Document and extraction filenames differ."
            )

        if document.file_hash != result.file_hash:

            raise ValueError(
                "Document and extraction hashes differ."
            )

        entity_ids = {
            entity.entity_id
            for entity in result.entities
        }

        if len(entity_ids) != len(result.entities):

            raise ValueError(
                "Duplicate entity mention identifiers."
            )

        relationship_ids = {
            relationship.relationship_id
            for relationship in result.relationships
        }

        if len(relationship_ids) != len(
            result.relationships
        ):

            raise ValueError(
                "Duplicate relationship identifiers."
            )

        for relationship in result.relationships:

            if (
                relationship.source_entity_id
                not in entity_ids
                or relationship.target_entity_id
                not in entity_ids
            ):

                raise ValueError(
                    "Relationship references an unknown entity."
                )

            if (
                relationship.date_entity_id is not None
                and relationship.date_entity_id
                not in entity_ids
            ):

                raise ValueError(
                    "Relationship references an unknown date."
                )

        payload = {
            "schema_version": self.SCHEMA_VERSION,
            "file_name": document.file_name,
            "file_hash": document.file_hash,

            "parsed_document": document.to_dict(),

            "raw_extraction": result.to_dict(),
        }

        path = self.document_path(
            document.file_name
        )

        self.write_json(
            path,
            payload
        )

        return path

    def load(
        self,
        file_name: str
    ) -> dict:

        path = self.document_path(
            file_name
        )

        with path.open(
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)

    def load_manifest(self) -> dict:

        path = (
            self.output_directory / "manifest.json"
        )

        with path.open(
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)

    def load_all(self) -> list[dict]:

        manifest = self.load_manifest()

        documents = []

        for entry in manifest["documents"]:

            payload = self.load(
                entry["file_name"]
            )

            if payload["file_hash"] != entry["file_hash"]:

                raise ValueError(
                    "Raw document hash differs from manifest."
                )

            documents.append(payload)

        return documents

    def save_manifest(
        self,
        documents: list[dict]
    ) -> Path:

        status_counts = Counter()
        entity_counts = Counter()
        relationship_counts = Counter()

        entries = []
        seen_files = set()

        for payload in documents:

            filename = payload["file_name"]

            if filename in seen_files:

                raise ValueError(
                    f"Duplicate document: {filename}"
                )

            seen_files.add(filename)

            result = payload["raw_extraction"]

            status_counts.update(
                [result["status"]]
            )

            entity_counts.update(
                entity["type"]
                for entity in result["entities"]
            )

            relationship_counts.update(
                relationship["relationship_type"]
                for relationship in result["relationships"]
            )

            entries.append({
                "file_name": filename,
                "file_hash": payload["file_hash"],

                "status": result["status"],

                "entity_count": len(
                    result["entities"]
                ),

                "relationship_count": len(
                    result["relationships"]
                ),

                "raw_file": self.document_path(
                    filename
                ).name,

                "warnings": result["warnings"],
                "errors": result["errors"],
            })

        entries.sort(
            key=lambda entry: entry["file_name"]
        )

        manifest = {
            "schema_version": self.SCHEMA_VERSION,

            "document_count": len(entries),

            "status_counts": dict(status_counts),

            "total_entities": sum(
                entity_counts.values()
            ),

            "entity_counts": dict(entity_counts),

            "total_relationships": sum(
                relationship_counts.values()
            ),

            "relationship_counts": dict(
                relationship_counts
            ),

            "documents": entries,
        }

        path = (
            self.output_directory / "manifest.json"
        )

        self.write_json(
            path,
            manifest
        )

        return path

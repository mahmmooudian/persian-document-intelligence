
from pathlib import Path

import pytest

from src.pdi.parsers.registry import ParserRegistry

from src.pdi.extraction.relationship_extractor import (
    RelationshipExtractor,
)

from src.pdi.storage.json_store import RawJSONStore


ROOT = Path(__file__).resolve().parents[1]
CORPUS = ROOT / "corpus"


@pytest.fixture(scope="module")
def parsed_results():

    registry = ParserRegistry()
    extractor = RelationshipExtractor()

    documents = registry.parse_directory(
        CORPUS
    )

    return [
        (
            document,
            extractor.extract(document)
        )
        for document in documents
    ]


@pytest.fixture
def store(tmp_path):

    return RawJSONStore(
        tmp_path / "raw"
    )


@pytest.fixture
def exported_store(store, parsed_results):

    payloads = []

    for document, result in parsed_results:

        store.save(document, result)

        payloads.append(
            store.load(document.file_name)
        )

    store.save_manifest(payloads)

    return store


def test_output_directory_creation(store):

    assert store.output_directory.is_dir()


def test_save_and_load_document(
    store,
    parsed_results
):

    document, result = parsed_results[0]

    path = store.save(
        document,
        result
    )

    assert path.is_file()

    payload = store.load(
        document.file_name
    )

    assert payload["file_name"] == document.file_name

    assert payload["file_hash"] == document.file_hash

    assert len(
        payload["raw_extraction"]["entities"]
    ) == len(result.entities)


def test_raw_text_preservation(
    exported_store,
    parsed_results
):

    for document, result in parsed_results:

        payload = exported_store.load(
            document.file_name
        )

        assert (
            payload["parsed_document"]["raw_text"]
            == document.raw_text
        )


def test_original_entity_text(
    exported_store,
    parsed_results
):

    for document, result in parsed_results:

        payload = exported_store.load(
            document.file_name
        )

        stored = payload[
            "raw_extraction"
        ]["entities"]

        assert [
            entity["text"]
            for entity in stored
        ] == [
            entity.text
            for entity in result.entities
        ]


def test_relationship_references(
    exported_store
):

    for payload in exported_store.load_all():

        result = payload["raw_extraction"]

        identifiers = {
            entity["entity_id"]
            for entity in result["entities"]
        }

        for relationship in result["relationships"]:

            assert (
                relationship["source_entity_id"]
                in identifiers
            )

            assert (
                relationship["target_entity_id"]
                in identifiers
            )

            date_id = relationship[
                "date_entity_id"
            ]

            assert (
                date_id is None
                or date_id in identifiers
            )


def test_all_documents_exported(
    exported_store
):

    assert len(
        exported_store.load_all()
    ) == 20


def test_manifest_document_count(
    exported_store
):

    manifest = exported_store.load_manifest()

    assert manifest["document_count"] == 20

    assert sum(
        manifest["status_counts"].values()
    ) == 20


def test_manifest_relationship_count(
    exported_store
):

    documents = exported_store.load_all()

    expected = sum(
        len(
            payload["raw_extraction"]["relationships"]
        )
        for payload in documents
    )

    manifest = exported_store.load_manifest()

    assert manifest["total_relationships"] == expected


def test_partial_document_preservation(
    exported_store
):

    payload = exported_store.load(
        "doc_08.pdf"
    )

    result = payload["raw_extraction"]

    assert result["status"] == "partial"
    assert result["warnings"]
    assert result["entities"] == []


def test_idempotent_json_export(
    store,
    parsed_results
):

    document, result = parsed_results[0]

    first_path = store.save(
        document,
        result
    )

    first = first_path.read_bytes()

    second_path = store.save(
        document,
        result
    )

    second = second_path.read_bytes()

    assert first_path == second_path

    assert first == second

    assert len(
        list(
            store.output_directory.glob("*.json")
        )
    ) == 1


def test_invalid_filename(store):

    with pytest.raises(ValueError):

        store.document_path(
            "../invalid.txt"
        )


def test_cross_company_identity(
    exported_store
):

    matched_subjects = set()

    for filename in (
        "doc_19.txt",
        "doc_20.txt"
    ):

        payload = exported_store.load(
            filename
        )

        result = payload["raw_extraction"]

        entities = {
            entity["entity_id"]: entity
            for entity in result["entities"]
        }

        person_ids = {
            relationship["source_entity_id"]
            for relationship in result["relationships"]
            if (
                relationship["relationship_type"]
                == "has_national_code"
                and entities[
                    relationship["target_entity_id"]
                ]["text"] == "0035385121"
            )
        }

        assert person_ids

        for relationship in result["relationships"]:

            if (
                relationship["source_entity_id"]
                in person_ids
                and relationship["relationship_type"]
                == "holds_position"
            ):

                matched_subjects.add(
                    relationship["target_entity_id"]
                )

    assert len(matched_subjects) >= 2

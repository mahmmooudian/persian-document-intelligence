
from pathlib import Path
import argparse
import sys


ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(ROOT))

sys.stdout.reconfigure(encoding="utf-8")

from src.pdi.parsers.registry import ParserRegistry

from src.pdi.extraction.relationship_extractor import (
    RelationshipExtractor,
)

from src.pdi.storage.json_store import RawJSONStore


def export_corpus(
    corpus_directory: Path,
    output_directory: Path
) -> dict:

    registry = ParserRegistry()
    extractor = RelationshipExtractor()

    store = RawJSONStore(
        output_directory
    )

    documents = registry.parse_directory(
        corpus_directory
    )

    filenames = [
        document.file_name
        for document in documents
    ]

    if len(filenames) != len(set(filenames)):

        raise ValueError(
            "Corpus contains duplicate filenames."
        )

    payloads = []

    print("=" * 70)
    print("RAW EXTRACTION EXPORT")
    print("=" * 70)

    for document in documents:

        result = extractor.extract(
            document
        )

        store.save(
            document,
            result
        )

        # Verify that the persisted JSON can be loaded.
        payload = store.load(
            document.file_name
        )

        payloads.append(payload)

        print(
            f"{document.file_name:15} | "
            f"{result.status:8} | "
            f"Entities: {len(result.entities):3} | "
            f"Relationships: {len(result.relationships):3}"
        )

    manifest_path = store.save_manifest(
        payloads
    )

    manifest = store.load_manifest()

    print("=" * 70)
    print("EXPORT SUMMARY")
    print("=" * 70)

    print(
        "Documents:",
        manifest["document_count"]
    )

    print(
        "Statuses:",
        manifest["status_counts"]
    )

    print(
        "Entities:",
        manifest["total_entities"]
    )

    print(
        "Relationships:",
        manifest["total_relationships"]
    )

    print(
        "Entity categories:",
        manifest["entity_counts"]
    )

    print(
        "Relationship categories:",
        manifest["relationship_counts"]
    )

    print(
        "Manifest:",
        manifest_path
    )

    return manifest


def main():

    parser = argparse.ArgumentParser(
        description="Export raw corpus extractions."
    )

    parser.add_argument(
        "corpus",
        nargs="?",
        default=str(ROOT / "corpus")
    )

    parser.add_argument(
        "--output",
        default=str(ROOT / "outputs" / "raw")
    )

    args = parser.parse_args()

    export_corpus(
        Path(args.corpus),
        Path(args.output)
    )


if __name__ == "__main__":
    main()

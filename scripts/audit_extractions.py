
from pathlib import Path
from collections import Counter
import sys


ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(ROOT))

from src.pdi.storage.json_store import RawJSONStore
from src.pdi.resolution.entity_resolver import EntityResolver


def audit_document(payload):

    lines = []

    parsed = payload["parsed_document"]
    result = payload["raw_extraction"]

    filename = payload["file_name"]

    resolver = EntityResolver()

    entities = {
        entity["entity_id"]: entity
        for entity in result["entities"]
    }

    def add(value=""):

        lines.append(str(value))

    add("=" * 100)
    add(f"DOCUMENT: {filename}")
    add(f"FORMAT: {parsed['detected_format']}")
    add(f"STATUS: {result['status']}")
    add("=" * 100)

    add()
    add("SECTION 1 - ORIGINAL EXTRACTED TEXT")
    add("-" * 100)

    add(parsed["raw_text"])

    add()
    add("SECTION 2 - ORIGINAL TABLE CONTENT")
    add("-" * 100)

    for table in parsed.get("tables", []):

        add(f"TABLE: {table['table_id']}")

        for cell in table["cells"]:

            if not cell["text"].strip():
                continue

            location = cell["location"]

            add(
                f"Row={location.get('row')} | "
                f"Column={location.get('column')} | "
                f"Raw={cell['text']!r}"
            )

        add()

    add()
    add("SECTION 3 - EXTRACTED ENTITIES")
    add("-" * 100)

    ordered = sorted(
        result["entities"],
        key=lambda entity: (
            entity["type"],
            entity["entity_id"]
        )
    )

    for index, entity in enumerate(
        ordered,
        start=1
    ):

        location = entity["location"]

        add(f"[E{index:03d}] {entity['type']}")

        add(
            "Readable: "
            + resolver.readable(entity)
        )

        add(
            "Original: "
            + repr(entity["text"])
        )

        add(
            "Method: "
            + entity["extraction_method"]
        )

        add(
            f"Page: {location.get('page')} | "
            f"Section: {location.get('section')} | "
            f"Table: {location.get('table')} | "
            f"Row: {location.get('row')} | "
            f"Column: {location.get('column')}"
        )

        add(
            f"Offsets: "
            f"{location.get('start_offset')} - "
            f"{location.get('end_offset')}"
        )

        add()

    add()
    add("SECTION 4 - EXTRACTED RELATIONSHIPS")
    add("-" * 100)

    for index, relation in enumerate(
        result["relationships"],
        start=1
    ):

        source = entities[
            relation["source_entity_id"]
        ]

        target = entities[
            relation["target_entity_id"]
        ]

        date = entities.get(
            relation.get("date_entity_id")
        )

        add(
            f"[R{index:03d}] "
            f"{relation['relationship_type']}"
        )

        add(
            "Source entity: "
            + resolver.readable(source)
        )

        add(
            "Target entity: "
            + resolver.readable(target)
        )

        add(
            f"Role: {relation.get('role')}"
        )

        add(
            "Date: "
            + (
                resolver.readable(date)
                if date else "Unknown"
            )
        )

        add(
            "Evidence: "
            + repr(relation["evidence_text"])
        )

        add(
            "Location: "
            + str(relation["location"])
        )

        add()

    add()
    add("SECTION 5 - EXTRACTION STATISTICS")
    add("-" * 100)

    counts = Counter(
        entity["type"]
        for entity in result["entities"]
    )

    for category, count in sorted(
        counts.items()
    ):

        add(f"{category}: {count}")

    relationship_counts = Counter(
        relation["relationship_type"]
        for relation in result["relationships"]
    )

    for category, count in sorted(
        relationship_counts.items()
    ):

        add(f"{category}: {count}")

    add()
    add(
        f"Total entities: {len(result['entities'])}"
    )

    add(
        f"Total relationships: "
        f"{len(result['relationships'])}"
    )

    add(f"Warnings: {result['warnings']}")
    add(f"Errors: {result['errors']}")

    add()

    return "\n".join(lines)


def main():

    raw_directory = ROOT / "outputs" / "raw"

    audit_directory = (
        ROOT / "outputs" / "reports" / "audit"
    )

    audit_directory.mkdir(
        parents=True,
        exist_ok=True
    )

    store = RawJSONStore(raw_directory)

    payloads = store.load_all()

    combined_reports = []

    for payload in payloads:

        report = audit_document(payload)

        filename = payload["file_name"]

        output_path = (
            audit_directory
            / f"{filename}.audit.txt"
        )

        output_path.write_text(
            report,
            encoding="utf-8"
        )

        combined_reports.append(report)

        print(f"Created: {output_path.name}")

    combined_path = (
        audit_directory
        / "complete_audit.txt"
    )

    combined_path.write_text(
        "\n\n".join(combined_reports),
        encoding="utf-8"
    )

    print("=" * 70)
    print("AUDIT EXPORT COMPLETED")
    print("Documents:", len(payloads))
    print("Combined report:", combined_path)


if __name__ == "__main__":
    main()

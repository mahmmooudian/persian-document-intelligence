
from pathlib import Path
from collections import Counter

import argparse
import sys


ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(ROOT))

sys.stdout.reconfigure(encoding="utf-8")

from src.pdi.parsers.registry import ParserRegistry

from src.pdi.extraction.relationship_extractor import (
    RelationshipExtractor,
)


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "paths",
        nargs="*"
    )

    args = parser.parse_args()

    registry = ParserRegistry()
    extractor = RelationshipExtractor()

    if args.paths:

        documents = [
            registry.parse(Path(path))
            for path in args.paths
        ]

    else:

        documents = registry.parse_directory(
            ROOT / "corpus"
        )

    total = Counter()

    for document in documents:

        result = extractor.extract(document)

        entities = {
            entity.entity_id: entity
            for entity in result.entities
        }

        print("\n" + "=" * 80)
        print("DOCUMENT:", result.file_name)
        print("STATUS:", result.status)
        print("ENTITIES:", len(result.entities))
        print("RELATIONSHIPS:", len(result.relationships))
        print("=" * 80)

        for relation in result.relationships:

            source = entities[
                relation.source_entity_id
            ]

            target = entities[
                relation.target_entity_id
            ]

            source_name = extractor.readable(source)
            target_name = extractor.readable(target)

            date = entities.get(
                relation.date_entity_id
            )

            print(
                source_name,
                "--",
                relation.relationship_type,
                "-->",
                target_name
            )

            print(
                "  Role:",
                relation.role or "-"
            )

            print(
                "  Date:",
                extractor.readable(date)
                if date else "-"
            )

            print(
                "  Source:",
                relation.location.file_name
            )

            print(
                "  Evidence:",
                repr(relation.evidence_text)
            )

            total[relation.relationship_type] += 1

    print("\n" + "=" * 80)
    print("RELATIONSHIP TOTALS")
    print("=" * 80)

    for kind, count in total.most_common():

        print(kind, ":", count)

    print(
        "TOTAL RELATIONSHIPS:",
        sum(total.values())
    )


if __name__ == "__main__":
    main()

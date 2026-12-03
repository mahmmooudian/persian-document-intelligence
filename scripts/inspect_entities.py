
from pathlib import Path

from collections import Counter

import argparse
import sys


ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(ROOT))

sys.stdout.reconfigure(encoding="utf-8")

from src.pdi.parsers.registry import ParserRegistry

from src.pdi.preprocessing.persian import PersianNormalizer
from src.pdi.preprocessing.pdf_text import PDFTextInterpreter

from src.pdi.extraction.models import EntityType

from src.pdi.extraction.named_entity_extractor import (
    NamedEntityExtractor,
)


def readable_name(entity):

    value = PersianNormalizer.normalize(
        entity.text
    ).text

    order = entity.metadata.get(
        "reading_order"
    )

    if order == "visual_rtl":

        return PDFTextInterpreter.reverse_visual_text(
            entity.text
        )

    if order == "reversed_words":

        return " ".join(
            reversed(value.split())
        )

    return value


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "paths",
        nargs="*"
    )

    args = parser.parse_args()

    registry = ParserRegistry()
    extractor = NamedEntityExtractor()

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

        print("\n" + "=" * 80)
        print("DOCUMENT:", document.file_name)
        print("STATUS:", result.status)
        print("=" * 80)

        names = [
            entity
            for entity in result.entities
            if entity.entity_type in {
                EntityType.PERSON,
                EntityType.ORGANISATION
            }
        ]

        for entity in names:

            print(
                entity.entity_type.value,
                "|",
                readable_name(entity),
                "|",
                entity.extraction_method
            )

            print("  RAW:", repr(entity.text))

        counts = Counter(
            entity.entity_type.value
            for entity in result.entities
        )

        total.update(counts)

        print("\nCOUNTS:", dict(counts))

    print("\n" + "=" * 80)
    print("CORPUS TOTALS")
    print("=" * 80)

    for category, count in total.most_common():

        print(category, ":", count)

    print("TOTAL MENTIONS:", sum(total.values()))


if __name__ == "__main__":
    main()

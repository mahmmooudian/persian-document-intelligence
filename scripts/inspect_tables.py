
from pathlib import Path
import argparse
import sys


ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(ROOT))

from src.pdi.parsers.registry import ParserRegistry
from src.pdi.preprocessing.persian import PersianNormalizer


def inspect_document(file_path: Path) -> None:

    registry = ParserRegistry()

    document = registry.parse(file_path)

    print("\n" + "=" * 80)
    print("DOCUMENT:", document.file_name)
    print("FORMAT:", document.detected_format)
    print("STATUS:", document.status)
    print("TABLES:", len(document.tables))
    print("=" * 80)

    for table in document.tables:

        print("\nTABLE:", table.table_id)
        print("PAGE:", table.location.page)
        print("-" * 80)

        for cell in table.cells:

            if not cell.text.strip():
                continue

            normalized = PersianNormalizer.normalize(
                cell.text
            ).text

            print(
                f"Row={cell.location.row} | "
                f"Column={cell.location.column} | "
                f"Raw={cell.text!r} | "
                f"Normalized={normalized!r}"
            )

    if not document.tables:

        print("\nNo tables detected.")
        print("\nTEXT BLOCKS:")
        print("-" * 80)

        for block in document.text_blocks:

            normalized = PersianNormalizer.normalize(
                block.text
            ).text

            print(
                f"Page={block.location.page} | "
                f"Section={block.location.section}"
            )

            print("Raw:", repr(block.text))
            print("Normalized:", normalized)
            print()


def main() -> None:

    parser = argparse.ArgumentParser(
        description="Inspect extracted document tables."
    )

    parser.add_argument(
        "files",
        nargs="+",
        help="Document paths to inspect."
    )

    args = parser.parse_args()

    for filename in args.files:

        inspect_document(
            Path(filename)
        )


if __name__ == "__main__":
    main()

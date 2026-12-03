
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(ROOT))

from src.pdi.parsers.registry import ParserRegistry
from src.pdi.preprocessing.persian import PersianNormalizer


def main():

    registry = ParserRegistry()

    documents = registry.parse_directory(
        ROOT / "corpus"
    )

    for document in documents:

        if document.status == "failed":
            continue

        print("\n" + "=" * 80)
        print("DOCUMENT:", document.file_name)
        print("FORMAT:", document.detected_format)
        print("STATUS:", document.status)
        print("=" * 80)

        if document.detected_format == "txt":

            for index, block in enumerate(
                document.text_blocks,
                start=1
            ):

                normalized = PersianNormalizer.normalize(
                    block.text
                )

                print(f"\nBLOCK {index}")
                print(normalized.text)

        elif document.detected_format in {"pdf", "docx"}:

            print("\nDOCUMENT HEADER:")

            for block in document.text_blocks[:3]:

                normalized = PersianNormalizer.normalize(
                    block.text
                )

                print(normalized.text)


if __name__ == "__main__":
    main()

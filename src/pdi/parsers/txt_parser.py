
from pathlib import Path

from .base import BaseParser
from ..models import (
    ParsedDocument,
    SourceLocation,
    TextBlock,
)


class TXTParser(BaseParser):
    """Parse Persian UTF-8 text documents."""

    def parse(self, file_path: Path) -> ParsedDocument:

        file_path = Path(file_path)

        document = self.create_document(
            file_path=file_path,
            detected_format="txt"
        )

        try:
            raw_bytes = file_path.read_bytes()

            raw_text = raw_bytes.decode(
                "utf-8",
                errors="strict"
            )

            document.raw_text = raw_text

            document.metadata["encoding"] = "utf-8"
            document.metadata["character_count"] = len(raw_text)
            document.metadata["line_count"] = len(
                raw_text.splitlines()
            )

            if not raw_text.strip():
                self.add_warning(
                    document,
                    "Document contains no usable text."
                )
                return document

            offset = 0

            for line_number, line in enumerate(
                raw_text.splitlines(keepends=True),
                start=1
            ):

                start_offset = offset
                end_offset = offset + len(line)

                if line.strip():

                    location = SourceLocation(
                        file_name=file_path.name,
                        start_offset=start_offset,
                        end_offset=end_offset,
                        section=f"line_{line_number}"
                    )

                    block = TextBlock(
                        text=line,
                        location=location,
                        block_type="line"
                    )

                    document.text_blocks.append(block)

                offset = end_offset

            document.metadata["block_count"] = len(
                document.text_blocks
            )

        except UnicodeDecodeError as error:

            self.add_error(
                document,
                f"UTF-8 decoding failed: {error}"
            )

        except OSError as error:

            self.add_error(
                document,
                f"File reading failed: {error}"
            )

        return document


from pathlib import Path
import logging

from ..models import ParsedDocument

from .base import BaseParser
from .detector import FileFormatDetector
from .txt_parser import TXTParser
from .pdf_parser import PDFParser
from .docx_parser import DOCXParser
from .html_parser import HTMLParser


logger = logging.getLogger(__name__)


class ParserRegistry:
    """Automatically select and execute document parsers."""

    def __init__(self) -> None:

        self.parsers: dict[str, BaseParser] = {
            "txt": TXTParser(),
            "pdf": PDFParser(),
            "docx": DOCXParser(),
            "html": HTMLParser(),
        }

    def register(
        self,
        file_format: str,
        parser: BaseParser
    ) -> None:
        """Register an additional document parser."""

        self.parsers[file_format.lower()] = parser

    def supported_formats(self) -> list[str]:
        """Return all supported document formats."""

        return sorted(self.parsers.keys())

    def parse(self, file_path: Path) -> ParsedDocument:
        """Detect the file format and execute its parser."""

        file_path = Path(file_path)
        detected_format = "unknown"

        try:

            detected_format = FileFormatDetector.detect(
                file_path
            )

            parser = self.parsers.get(detected_format)

            if parser is None:

                return ParsedDocument(
                    file_name=file_path.name,
                    file_path=str(file_path),
                    detected_format=detected_format,
                    file_hash=BaseParser.calculate_file_hash(
                        file_path
                    ),
                    file_size=file_path.stat().st_size,
                    status="failed",
                    errors=[
                        f"Unsupported format: {detected_format}"
                    ]
                )

            document = parser.parse(file_path)

            document.metadata["original_extension"] = (
                file_path.suffix.lower()
            )

            document.metadata["detected_format"] = (
                detected_format
            )

            document.metadata["parser_name"] = (
                parser.__class__.__name__
            )

            return document

        except Exception as error:

            logger.exception(
                "Document processing failed: %s",
                file_path.name
            )

            return ParsedDocument(
                file_name=file_path.name,
                file_path=str(file_path),
                detected_format=detected_format,
                status="failed",
                errors=[str(error)]
            )

    def parse_directory(
        self,
        directory: Path
    ) -> list[ParsedDocument]:
        """Process every file inside a corpus directory."""

        directory = Path(directory)

        if not directory.is_dir():
            raise NotADirectoryError(
                f"Invalid corpus directory: {directory}"
            )

        files = sorted(
            (
                path
                for path in directory.rglob("*")
                if path.is_file()
            ),
            key=lambda path: path.as_posix()
        )

        return [
            self.parse(file_path)
            for file_path in files
        ]

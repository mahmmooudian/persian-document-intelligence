
from abc import ABC, abstractmethod
from pathlib import Path
import hashlib
import logging

from ..models import ParsedDocument


logger = logging.getLogger(__name__)


class BaseParser(ABC):
    """Abstract base class for all document parsers."""

    @abstractmethod
    def parse(self, file_path: Path) -> ParsedDocument:
        """Parse a document and return a unified result."""
        raise NotImplementedError

    @staticmethod
    def calculate_file_hash(file_path: Path) -> str:
        """Calculate the SHA-256 hash of the original file."""

        sha256 = hashlib.sha256()

        with file_path.open("rb") as file:
            for chunk in iter(lambda: file.read(65536), b""):
                sha256.update(chunk)

        return sha256.hexdigest()

    def create_document(
        self,
        file_path: Path,
        detected_format: str
    ) -> ParsedDocument:
        """Create a document with standard file metadata."""

        file_path = Path(file_path)

        if not file_path.is_file():
            raise FileNotFoundError(
                f"Document not found: {file_path}"
            )

        return ParsedDocument(
            file_name=file_path.name,
            file_path=str(file_path),
            detected_format=detected_format,
            file_hash=self.calculate_file_hash(file_path),
            file_size=file_path.stat().st_size
        )

    @staticmethod
    def add_warning(
        document: ParsedDocument,
        message: str
    ) -> None:
        """Record a warning without losing extracted data."""

        document.warnings.append(message)

        if document.status == "success":
            document.status = "partial"

        logger.warning(
            "%s: %s",
            document.file_name,
            message
        )

    @staticmethod
    def add_error(
        document: ParsedDocument,
        message: str
    ) -> None:
        """Record a document processing failure."""

        document.errors.append(message)
        document.status = "failed"

        logger.error(
            "%s: %s",
            document.file_name,
            message
        )

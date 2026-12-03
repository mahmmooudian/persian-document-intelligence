
from pathlib import Path
from zipfile import ZipFile, is_zipfile
import re


class FileFormatDetector:
    """Detect document formats using signatures and content."""

    PDF_SIGNATURE = b"%PDF-"

    OLE_SIGNATURE = bytes.fromhex(
        "D0CF11E0A1B11AE1"
    )

    @classmethod
    def detect(cls, file_path: Path) -> str:
        """Return the actual document format."""

        file_path = Path(file_path)

        if not file_path.is_file():
            raise FileNotFoundError(
                f"File not found: {file_path}"
            )

        with file_path.open("rb") as file:
            header = file.read(8192)

        if not header:
            return "empty"

        # PDF signature
        if header.startswith(cls.PDF_SIGNATURE):
            return "pdf"

        # Legacy Microsoft Office formats
        if header.startswith(cls.OLE_SIGNATURE):
            if file_path.suffix.lower() == ".xls":
                return "xls"

            return "ole"

        # ZIP-based Microsoft Office formats
        if is_zipfile(file_path):
            with ZipFile(file_path) as archive:
                names = set(archive.namelist())

                if "word/document.xml" in names:
                    return "docx"

                if "xl/workbook.xml" in names:
                    return "xlsx"

            return "zip"

        # Text-based formats
        try:
            text = header.decode(
                "utf-8-sig",
                errors="strict"
            )
        except UnicodeDecodeError:
            # The header may end inside a UTF-8 character.
            try:
                text = file_path.read_bytes().decode(
                    "utf-8-sig",
                    errors="strict"
                )
            except UnicodeDecodeError:
                return "unknown"

        # HTML detection, including HTML disguised as XLS
        html_pattern = (
            r"<!doctype\s+html|"
            r"<html\b|"
            r"<table\b|"
            r"<head\b|"
            r"<body\b"
        )

        if re.search(
            html_pattern,
            text,
            flags=re.IGNORECASE
        ):
            return "html"

        # Plain text detection
        if "\x00" in text:
            return "unknown"

        if text.strip():
            return "txt"

        return "empty"


from dataclasses import dataclass, field, asdict
from typing import Any, Optional


@dataclass
class SourceLocation:
    """Location of extracted content in the source document."""

    file_name: str
    page: Optional[int] = None
    paragraph: Optional[int] = None
    table: Optional[int] = None
    row: Optional[int] = None
    column: Optional[int] = None
    start_offset: Optional[int] = None
    end_offset: Optional[int] = None
    bbox: Optional[tuple[float, float, float, float]] = None
    section: Optional[str] = None


@dataclass
class TextBlock:
    """Original text and its source location."""

    text: str
    location: SourceLocation
    block_type: str = "text"


@dataclass
class TableCell:
    """A raw table cell with provenance."""

    text: str
    location: SourceLocation
    row_span: int = 1
    column_span: int = 1


@dataclass
class DocumentTable:
    """Structured representation of a document table."""

    table_id: int
    location: SourceLocation
    cells: list[TableCell] = field(default_factory=list)


@dataclass
class ParsedDocument:
    """Unified result returned by every document parser."""

    file_name: str
    file_path: str
    detected_format: str
    file_hash: str = ""
    file_size: int = 0
    page_count: Optional[int] = None

    raw_text: str = ""

    text_blocks: list[TextBlock] = field(default_factory=list)
    tables: list[DocumentTable] = field(default_factory=list)

    status: str = "success"
    warnings: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)

    metadata: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        """Convert the document into a serializable dictionary."""
        return asdict(self)

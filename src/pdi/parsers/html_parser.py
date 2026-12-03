
from pathlib import Path

from bs4 import BeautifulSoup

from .base import BaseParser
from ..models import (
    ParsedDocument,
    SourceLocation,
    TextBlock,
    DocumentTable,
    TableCell,
)


class HTMLParser(BaseParser):
    """Parse HTML documents, including HTML disguised as XLS."""

    @staticmethod
    def parse_span(value) -> int:
        """Safely parse rowspan and colspan attributes."""

        try:
            return max(1, int(value))
        except (TypeError, ValueError):
            return 1

    def parse(self, file_path: Path) -> ParsedDocument:

        file_path = Path(file_path)

        document = self.create_document(
            file_path=file_path,
            detected_format="html"
        )

        try:

            raw_bytes = file_path.read_bytes()

            html_content = raw_bytes.decode(
                "utf-8",
                errors="strict"
            )

            soup = BeautifulSoup(
                html_content,
                "html.parser"
            )

            document.metadata["encoding"] = "utf-8"

            document.metadata["original_extension"] = (
                file_path.suffix.lower()
            )

            # Preserve the original HTML source.
            document.metadata["original_html"] = (
                html_content
            )

            # Remove non-content elements from the
            # parsed representation, not the source.
            for element in soup.find_all(
                ["script", "style", "noscript"]
            ):
                element.decompose()

            document.raw_text = soup.get_text(
                separator="\n",
                strip=False
            )

            # Extract tables with structural provenance.
            html_tables = soup.find_all("table")

            for table_index, table in enumerate(
                html_tables,
                start=1
            ):

                document_table = DocumentTable(
                    table_id=table_index,
                    location=SourceLocation(
                        file_name=file_path.name,
                        table=table_index,
                        section="html_table"
                    )
                )

                occupied = set()

                rows = [
                    row
                    for row in table.find_all("tr")
                    if row.find_parent("table") is table
                ]

                for row_index, row in enumerate(rows):

                    column_index = 0

                    cells = row.find_all(
                        ["td", "th"],
                        recursive=False
                    )

                    for cell in cells:

                        while (
                            row_index,
                            column_index
                        ) in occupied:

                            column_index += 1

                        text = cell.get_text(
                            separator="",
                            strip=False
                        )

                        row_span = self.parse_span(
                            cell.get("rowspan", 1)
                        )

                        column_span = self.parse_span(
                            cell.get("colspan", 1)
                        )

                        location = SourceLocation(
                            file_name=file_path.name,
                            table=table_index,
                            row=row_index,
                            column=column_index,
                            section="html_cell"
                        )

                        document_table.cells.append(
                            TableCell(
                                text=text,
                                location=location,
                                row_span=row_span,
                                column_span=column_span
                            )
                        )

                        # Reserve grid positions occupied
                        # by merged cells.
                        for r in range(
                            row_index,
                            row_index + row_span
                        ):

                            for c in range(
                                column_index,
                                column_index + column_span
                            ):

                                occupied.add((r, c))

                        column_index += column_span

                document.tables.append(document_table)

            # Extract text outside tables.
            outside_index = 0

            for node in soup.find_all(string=True):

                if node.find_parent("table"):
                    continue

                text = str(node)

                if not text.strip():
                    continue

                outside_index += 1

                document.text_blocks.append(
                    TextBlock(
                        text=text,
                        location=SourceLocation(
                            file_name=file_path.name,
                            section=(
                                f"html_text_{outside_index}"
                            )
                        ),
                        block_type="html_text"
                    )
                )

            total_cells = sum(
                len(table.cells)
                for table in document.tables
            )

            document.metadata.update({
                "character_count": len(
                    document.raw_text
                ),
                "table_count": len(document.tables),
                "cell_count": total_cells,
                "block_count": len(
                    document.text_blocks
                ),
                "raw_text_is_assembled": True,
                "extension_mismatch": (
                    file_path.suffix.lower()
                    not in {".html", ".htm"}
                )
            })

            if not document.raw_text.strip():

                self.add_warning(
                    document,
                    "No usable text extracted from HTML."
                )

        except UnicodeDecodeError as error:

            self.add_error(
                document,
                f"HTML decoding failed: {error}"
            )

        except Exception as error:

            self.add_error(
                document,
                f"HTML parsing failed: {error}"
            )

        return document

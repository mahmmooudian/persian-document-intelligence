
from pathlib import Path

import pymupdf

from .base import BaseParser
from ..models import (
    ParsedDocument,
    SourceLocation,
    TextBlock,
    DocumentTable,
    TableCell,
)


class PDFParser(BaseParser):
    """Extract text, tables and provenance from PDF documents."""

    def parse(self, file_path: Path) -> ParsedDocument:

        file_path = Path(file_path)

        document = self.create_document(
            file_path=file_path,
            detected_format="pdf"
        )

        page_texts = []
        empty_pages = []
        table_counter = 0

        try:

            with pymupdf.open(str(file_path)) as pdf:

                document.page_count = len(pdf)

                document.metadata["pdf_metadata"] = dict(
                    pdf.metadata or {}
                )

                document.metadata["encrypted"] = bool(
                    pdf.needs_pass
                )

                if pdf.needs_pass:
                    self.add_error(
                        document,
                        "PDF requires a password."
                    )
                    return document

                for page_index, page in enumerate(
                    pdf,
                    start=1
                ):

                    try:

                        page_text = page.get_text(
                            "text",
                            sort=False
                        )

                        page_texts.append(page_text)

                        if not page_text.strip():

                            empty_pages.append(page_index)

                            self.add_warning(
                                document,
                                f"Page {page_index} has no "
                                "extractable text. OCR may be required."
                            )

                        blocks = page.get_text(
                            "blocks",
                            sort=False
                        )

                        for block in blocks:

                            if len(block) < 7:
                                continue

                            x0, y0, x1, y1 = block[:4]
                            text = block[4]
                            block_number = block[5]
                            block_type = block[6]

                            if block_type != 0:
                                continue

                            if not text.strip():
                                continue

                            location = SourceLocation(
                                file_name=file_path.name,
                                page=page_index,
                                bbox=(
                                    float(x0),
                                    float(y0),
                                    float(x1),
                                    float(y1)
                                ),
                                section=f"block_{block_number}"
                            )

                            document.text_blocks.append(
                                TextBlock(
                                    text=text,
                                    location=location,
                                    block_type="pdf_text"
                                )
                            )

                        # Extract tables independently.
                        try:

                            table_finder = page.find_tables()

                            for table in table_finder.tables:

                                table_counter += 1

                                table_location = SourceLocation(
                                    file_name=file_path.name,
                                    page=page_index,
                                    table=table_counter,
                                    bbox=tuple(
                                        float(v)
                                        for v in table.bbox
                                    )
                                )

                                extracted_table = DocumentTable(
                                    table_id=table_counter,
                                    location=table_location
                                )

                                rows = table.extract()

                                for row_index, row in enumerate(
                                    rows
                                ):

                                    for column_index, value in enumerate(
                                        row
                                    ):

                                        if value is None:
                                            continue

                                        cell_location = SourceLocation(
                                            file_name=file_path.name,
                                            page=page_index,
                                            table=table_counter,
                                            row=row_index,
                                            column=column_index
                                        )

                                        extracted_table.cells.append(
                                            TableCell(
                                                text=str(value),
                                                location=cell_location
                                            )
                                        )

                                document.tables.append(
                                    extracted_table
                                )

                        except Exception as error:

                            self.add_warning(
                                document,
                                f"Table extraction failed on "
                                f"page {page_index}: {error}"
                            )

                    except Exception as error:

                        self.add_warning(
                            document,
                            f"Page {page_index} processing "
                            f"failed: {error}"
                        )

            # Preserve page separation without cleaning text.
            document.raw_text = "\f".join(page_texts)

            document.metadata.update({
                "character_count": len(document.raw_text),
                "block_count": len(document.text_blocks),
                "table_count": len(document.tables),
                "empty_pages": empty_pages,
                "ocr_applied": False,
                "ocr_required": bool(empty_pages),
                "page_separator": "form_feed"
            })

            if not document.raw_text.strip():

                self.add_warning(
                    document,
                    "No usable document text was extracted."
                )

        except Exception as error:

            self.add_error(
                document,
                f"PDF parsing failed: {error}"
            )

        return document

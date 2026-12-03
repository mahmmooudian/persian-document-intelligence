
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn

from .base import BaseParser
from ..models import (
    ParsedDocument,
    SourceLocation,
    TextBlock,
    DocumentTable,
    TableCell,
)


class DOCXParser(BaseParser):
    """Extract Persian text, tables and text boxes from DOCX."""

    @staticmethod
    def xml_text(element) -> str:
        """Read text nodes without normalizing their content."""

        return "".join(
            node.text or ""
            for node in element.iter(qn("w:t"))
        )

    def parse(self, file_path: Path) -> ParsedDocument:

        file_path = Path(file_path)

        document = self.create_document(
            file_path=file_path,
            detected_format="docx"
        )

        text_parts = []
        textbox_count = 0
        table_count = 0

        try:

            word = Document(str(file_path))

            # Main document paragraphs
            for index, paragraph in enumerate(
                word.paragraphs,
                start=1
            ):

                text = paragraph.text

                if not text.strip():
                    continue

                text_parts.append(text)

                document.text_blocks.append(
                    TextBlock(
                        text=text,
                        location=SourceLocation(
                            file_name=file_path.name,
                            paragraph=index,
                            section="body"
                        ),
                        block_type="paragraph"
                    )
                )

            # Main document tables
            for table_index, table in enumerate(
                word.tables,
                start=1
            ):

                table_count += 1

                document_table = DocumentTable(
                    table_id=table_index,
                    location=SourceLocation(
                        file_name=file_path.name,
                        table=table_index,
                        section="body"
                    )
                )

                seen_cells = set()

                for row_index, row in enumerate(table.rows):

                    for column_index, cell in enumerate(
                        row.cells
                    ):

                        # Avoid repeating merged cells.
                        if cell._tc in seen_cells:
                            continue

                        seen_cells.add(cell._tc)

                        text = cell.text

                        document_table.cells.append(
                            TableCell(
                                text=text,
                                location=SourceLocation(
                                    file_name=file_path.name,
                                    table=table_index,
                                    row=row_index,
                                    column=column_index,
                                    section="body"
                                )
                            )
                        )

                        if text.strip():
                            text_parts.append(text)

                document.tables.append(document_table)

            # Headers and footers
            seen_parts = set()
            xml_roots = [("body", word.element)]

            for section_index, section in enumerate(
                word.sections,
                start=1
            ):

                for section_name, container in (
                    ("header", section.header),
                    ("footer", section.footer),
                    ("first_page_header", section.first_page_header),
                    ("first_page_footer", section.first_page_footer),
                    ("even_page_header", section.even_page_header),
                    ("even_page_footer", section.even_page_footer),
                ):

                    if container.is_linked_to_previous:
                        continue

                    root = container._element

                    if root in seen_parts:
                        continue

                    seen_parts.add(root)

                    label = (
                        f"{section_name}_{section_index}"
                    )

                    xml_roots.append((label, root))

                    for index, paragraph in enumerate(
                        container.paragraphs,
                        start=1
                    ):

                        text = paragraph.text

                        if not text.strip():
                            continue

                        text_parts.append(text)

                        document.text_blocks.append(
                            TextBlock(
                                text=text,
                                location=SourceLocation(
                                    file_name=file_path.name,
                                    paragraph=index,
                                    section=label
                                ),
                                block_type=section_name
                            )
                        )

            # Read text boxes from underlying XML.
            # Prefer Choice over duplicate Fallback branches.
            for section_name, root in xml_roots:

                for textbox in root.iter(
                    qn("w:txbxContent")
                ):

                    if any(
                        ancestor.tag.endswith("}Fallback")
                        for ancestor in textbox.iterancestors()
                    ):
                        continue

                    paragraphs = [
                        self.xml_text(paragraph)
                        for paragraph in textbox.iter(qn("w:p"))
                    ]

                    text = "\n".join(paragraphs)

                    if not text.strip():
                        continue

                    textbox_count += 1
                    text_parts.append(text)

                    document.text_blocks.append(
                        TextBlock(
                            text=text,
                            location=SourceLocation(
                                file_name=file_path.name,
                                section=(
                                    f"{section_name}_"
                                    f"textbox_{textbox_count}"
                                )
                            ),
                            block_type="textbox"
                        )
                    )

            document.raw_text = "\n".join(text_parts)

            document.metadata.update({
                "character_count": len(document.raw_text),
                "paragraph_count": len(word.paragraphs),
                "block_count": len(document.text_blocks),
                "table_count": table_count,
                "textbox_count": textbox_count,
                "section_count": len(word.sections),
                "raw_text_is_assembled": True
            })

            if not document.raw_text.strip():

                self.add_warning(
                    document,
                    "No usable text extracted from DOCX."
                )

        except Exception as error:

            document.raw_text = "\n".join(text_parts)

            self.add_error(
                document,
                f"DOCX parsing failed: {error}"
            )

        return document

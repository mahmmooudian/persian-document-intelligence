
from dataclasses import replace
from collections import defaultdict
import re

from ..models import (
    ParsedDocument,
    TableCell,
)

from ..preprocessing.persian import PersianNormalizer
from ..preprocessing.pdf_text import PDFTextInterpreter

from .models import (
    EntityType,
    ExtractedEntity,
    ExtractionResult,
)

from .scalar_extractor import ScalarExtractor


class ContextualExtractor(ScalarExtractor):
    """
    Extend scalar extraction with PDF table context
    and reversed financial amount patterns.
    """

    NUMERIC = re.compile(
        r"(?:[0-9]{1,3}(?:,[0-9]{3})+|[0-9]+)"
        r"(?:\.[0-9]+)?"
    )

    REVERSED_AMOUNT = re.compile(
        r"(?:ریال|تومان|دلار|یورو)"
        r"\s*"
        r"(?:(?:هزار\s+میلیارد|میلیون|میلیارد|هزار)\s*)?"
        r"(?P<number>"
        r"(?:[0-9]{1,3}(?:,[0-9]{3})+|[0-9]+)"
        r"(?:\.[0-9]+)?"
        r")"
        r"(?![0-9,./])"
    )

    @staticmethod
    def is_number(text: str) -> bool:

        return bool(
            ContextualExtractor.NUMERIC.fullmatch(text)
        )

    @staticmethod
    def group_rows(table):

        rows = defaultdict(dict)

        for cell in table.cells:

            row = cell.location.row
            column = cell.location.column

            if row is None or column is None:
                continue

            if cell.text.strip():
                rows[row][column] = cell

        return dict(rows)

    def make_cell_entity(
        self,
        document: ParsedDocument,
        cell: TableCell,
        entity_type: EntityType,
        method: str,
        context: dict | None = None
    ) -> ExtractedEntity:

        raw = cell.text

        location = replace(
            cell.location,
            start_offset=0,
            end_offset=len(raw)
        )

        entity_id = self.generate_entity_id(
            document.file_hash,
            entity_type,
            raw,
            location
        )

        metadata = {
            "offset_scope": "source_block_or_cell",
        }

        if context:
            metadata.update(context)

        return ExtractedEntity(
            entity_id=entity_id,
            entity_type=entity_type,
            text=raw,
            location=location,
            extraction_method=method,
            metadata=metadata
        )

    def extract_reversed_amounts(
        self,
        document: ParsedDocument
    ) -> list[ExtractedEntity]:

        entities = []

        if document.detected_format != "pdf":
            return entities

        for block in document.text_blocks:

            normalized = PersianNormalizer.normalize(
                block.text
            )

            for match in self.REVERSED_AMOUNT.finditer(
                normalized.text
            ):

                start, end = normalized.original_span(
                    *match.span()
                )

                raw = block.text[start:end]

                location = replace(
                    block.location,
                    start_offset=start,
                    end_offset=end
                )

                entity_id = self.generate_entity_id(
                    document.file_hash,
                    EntityType.AMOUNT,
                    raw,
                    location
                )

                entities.append(
                    ExtractedEntity(
                        entity_id=entity_id,
                        entity_type=EntityType.AMOUNT,
                        text=raw,
                        location=location,
                        extraction_method=(
                            "pdf_reversed_amount"
                        ),
                        metadata={
                            "offset_scope": (
                                "source_block_or_cell"
                            ),
                            "reading_order": "reversed_words"
                        }
                    )
                )

        return entities

    @staticmethod
    def identify_header(
        text: str
    ) -> EntityType | None:

        if "کد ملی" in text:

            if "حقوقی" in text:
                return EntityType.NATIONAL_ID

            return EntityType.NATIONAL_CODE

        if "شناسه ملی" in text:
            return EntityType.NATIONAL_ID

        if "نام مدیرعامل" in text:
            return EntityType.PERSON

        if "نام نماینده" in text:
            return EntityType.PERSON

        if "اسامی سهامداران" in text:
            return EntityType.ORGANISATION

        if "تعداد سهام" in text:
            return EntityType.SHARE_COUNT

        if "درصد" in text:
            return EntityType.PERCENTAGE

        if (
            "ریال" in text
            or "تومان" in text
        ):
            return EntityType.AMOUNT

        return None

    def valid_cell(
        self,
        value: str,
        entity_type: EntityType
    ) -> bool:

        if not value:
            return False

        if entity_type == EntityType.NATIONAL_CODE:

            return bool(
                re.fullmatch(r"[0-9]{10}", value)
            )

        if entity_type == EntityType.NATIONAL_ID:

            return bool(
                re.fullmatch(r"[0-9]{11}", value)
            )

        if entity_type in {
            EntityType.AMOUNT,
            EntityType.SHARE_COUNT
        }:
            return self.is_number(value)

        if entity_type == EntityType.PERCENTAGE:

            number = value.strip("%٪ ")

            return self.is_number(number)

        if entity_type in {
            EntityType.PERSON,
            EntityType.ORGANISATION
        }:

            if (
                "جمع" in value
                or "فاقد نماینده" in value
            ):
                return False

            return bool(
                re.search(r"[\u0600-\u06ff]", value)
            )

        return False

    def extract_standard_tables(
        self,
        document: ParsedDocument
    ) -> list[ExtractedEntity]:

        entities = []

        previous_headers = {}
        previous_page = None
        previous_columns = set()
        previous_header_only = False

        for table in document.tables:

            rows = self.group_rows(table)

            if not rows:
                continue

            row_numbers = sorted(rows)

            # PDF reversal is inferred from the first
            # two possible header rows.
            sample_headers = [
                cell.text
                for row_number in row_numbers[:2]
                for cell in rows[row_number].values()
            ]

            reversed_order = (
                document.detected_format == "pdf"
                and PDFTextInterpreter.detect_reversed_headers(
                    sample_headers
                )
            )

            headers = {}
            data_rows = []

            for row_number in row_numbers:

                row = rows[row_number]

                interpreted = {
                    column: PDFTextInterpreter.interpret(
                        cell.text,
                        reversed_order
                    )
                    for column, cell in row.items()
                }

                row_headers = {}

                # Numeric values indicate a possible data row.
                numeric_count = sum(
                    bool(re.search(r"[0-9]", value))
                    for value in interpreted.values()
                )

                if (
                    numeric_count == 0
                    and not data_rows
                ):

                    for column, value in interpreted.items():

                        entity_type = self.identify_header(
                            value
                        )

                        if entity_type is not None:

                            row_headers[column] = (
                                entity_type,
                                row[column]
                            )

                    if row_headers:

                        headers.update(row_headers)
                        continue

                data_rows.append(row_number)

            # Handle split header and value tables
            # on the same PDF page.
            columns = {
                column
                for row in rows.values()
                for column in row
            }

            if (
                not headers
                and previous_headers
                and previous_header_only
                and table.location.page == previous_page
                and table.location.page is not None
                and columns == previous_columns
            ):

                headers = previous_headers.copy()

                reversed_order = True

            for row_number in data_rows:

                row = rows[row_number]

                for column, cell in row.items():

                    if column not in headers:
                        continue

                    entity_type, header_cell = headers[column]

                    value = PDFTextInterpreter.interpret(
                        cell.text,
                        reversed_order
                    )

                    if not self.valid_cell(
                        value,
                        entity_type
                    ):
                        continue

                    header_text = (
                        PDFTextInterpreter.interpret(
                            header_cell.text,
                            reversed_order
                        )
                    )

                    entities.append(
                        self.make_cell_entity(
                            document,
                            cell,
                            entity_type,
                            "table_header_context",
                            {
                                "header_evidence": (
                                    header_cell.text
                                ),
                                "header_table": (
                                    header_cell.location.table
                                ),
                                "header_row": (
                                    header_cell.location.row
                                ),
                                "header_column": (
                                    header_cell.location.column
                                ),
                                "reading_order": (
                                    "visual_rtl"
                                    if reversed_order
                                    else "normal"
                                )
                            }
                        )
                    )

            previous_headers = headers
            previous_page = table.location.page
            previous_columns = columns

            previous_header_only = bool(
                headers and not data_rows
            )

        return entities

    def extract_board_tables(
        self,
        document: ParsedDocument
    ) -> list[ExtractedEntity]:
        """
        Detect board-member rows using table structure
        and identifier lengths.

        Historical versus newly appointed representatives
        are not assigned automatically here.
        """

        entities = []

        if document.detected_format != "pdf":
            return entities

        for table in document.tables:

            rows = self.group_rows(table)

            if len(rows) < 3:
                continue

            header_texts = [
                cell.text
                for row_number in sorted(rows)[:2]
                for cell in rows[row_number].values()
            ]

            reversed_order = (
                PDFTextInterpreter.detect_reversed_headers(
                    header_texts
                )
            )

            combined_headers = " ".join(
                PDFTextInterpreter.interpret(
                    text,
                    reversed_order
                )
                for text in header_texts
            )

            # Require semantic board/representative evidence.
            if not (
                "نماینده" in combined_headers
                and "مدیره" in combined_headers
            ):
                continue

            for row_number, row in rows.items():

                values = {
                    column: PersianNormalizer.normalize(
                        cell.text
                    ).text
                    for column, cell in row.items()
                }

                national_codes = [
                    column
                    for column, value in values.items()
                    if re.fullmatch(r"[0-9]{10}", value)
                ]

                national_ids = [
                    column
                    for column, value in values.items()
                    if re.fullmatch(r"[0-9]{11}", value)
                ]

                # Require a single identifier of each kind.
                if (
                    len(national_codes) != 1
                    or len(national_ids) != 1
                ):
                    continue

                code_column = national_codes[0]
                id_column = national_ids[0]

                # Validate the observed row layout.
                if id_column - code_column != 3:
                    continue

                candidates = [
                    (
                        code_column,
                        EntityType.NATIONAL_CODE
                    ),
                    (
                        code_column + 1,
                        EntityType.PERSON
                    ),
                    (
                        id_column,
                        EntityType.NATIONAL_ID
                    ),
                    (
                        id_column + 1,
                        EntityType.ORGANISATION
                    )
                ]

                for column, entity_type in candidates:

                    cell = row.get(column)

                    if cell is None:
                        continue

                    value = PDFTextInterpreter.interpret(
                        cell.text,
                        reversed_order
                    )

                    if not self.valid_cell(
                        value,
                        entity_type
                    ):
                        continue

                    entities.append(
                        self.make_cell_entity(
                            document,
                            cell,
                            entity_type,
                            "board_table_row_context",
                            {
                                "reading_order": (
                                    "visual_rtl"
                                    if reversed_order
                                    else "normal"
                                ),
                                "row_layout_inferred": True
                            }
                        )
                    )

        return entities

    def extract(
        self,
        document: ParsedDocument
    ) -> ExtractionResult:

        result = super().extract(document)

        if document.status == "failed":
            return result

        result.entities.extend(
            self.extract_reversed_amounts(document)
        )

        result.entities.extend(
            self.extract_standard_tables(document)
        )

        result.entities.extend(
            self.extract_board_tables(document)
        )

        # Remove exact repeated processing of the same
        # source mention, not different source mentions.
        unique = {}

        for entity in result.entities:

            unique.setdefault(
                entity.entity_id,
                entity
            )

        result.entities = list(unique.values())

        result.metadata.update({
            "entity_count": len(result.entities),
            "extraction_engine": "context_aware_v2",
            "pdf_table_context_applied": (
                document.detected_format == "pdf"
                and bool(document.tables)
            )
        })

        return result

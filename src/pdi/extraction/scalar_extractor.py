
from dataclasses import replace, asdict
import hashlib
import json

from ..models import (
    ParsedDocument,
    SourceLocation,
)

from ..preprocessing.persian import PersianNormalizer

from .models import (
    EntityType,
    ExtractedEntity,
    ExtractionResult,
)

from .patterns import ExtractionPatterns


class ScalarExtractor:
    """
    Extract dates, amounts, identifiers and other structured
    mentions using deterministic regular expressions.
    """

    RULES = (
        (EntityType.DATE, ExtractionPatterns.DATE),
        (EntityType.AMOUNT, ExtractionPatterns.AMOUNT),
        (EntityType.NATIONAL_ID, ExtractionPatterns.NATIONAL_ID),
        (EntityType.NATIONAL_CODE, ExtractionPatterns.NATIONAL_CODE),
        (
            EntityType.REGISTRATION_NUMBER,
            ExtractionPatterns.REGISTRATION_NUMBER,
        ),
        (
            EntityType.PERCENTAGE,
            ExtractionPatterns.PERCENTAGE,
        ),
        (
            EntityType.SHARE_COUNT,
            ExtractionPatterns.SHARE_COUNT,
        ),
        (EntityType.ROLE, ExtractionPatterns.ROLE),
    )

    @staticmethod
    def generate_entity_id(
        file_hash: str,
        entity_type: EntityType,
        text: str,
        location: SourceLocation
    ) -> str:

        payload = json.dumps(
            {
                "file_hash": file_hash,
                "type": entity_type.value,
                "text": text,
                "location": asdict(location),
            },
            ensure_ascii=False,
            sort_keys=True
        )

        return hashlib.sha256(
            payload.encode("utf-8")
        ).hexdigest()

    def extract_text(
        self,
        text: str,
        location: SourceLocation,
        file_hash: str
    ) -> list[ExtractedEntity]:

        normalized = PersianNormalizer.normalize(text)

        entities = []

        base_offset = location.start_offset or 0

        for entity_type, pattern in self.RULES:

            for match in pattern.finditer(normalized.text):

                if "value" in match.groupdict():

                    start, end = match.span("value")

                else:

                    start, end = match.span()

                original_start, original_end = (
                    normalized.original_span(start, end)
                )

                original_text = text[
                    original_start:original_end
                ]

                entity_location = replace(
                    location,
                    start_offset=base_offset + original_start,
                    end_offset=base_offset + original_end
                )

                entity_id = self.generate_entity_id(
                    file_hash=file_hash,
                    entity_type=entity_type,
                    text=original_text,
                    location=entity_location
                )

                entities.append(
                    ExtractedEntity(
                        entity_id=entity_id,
                        entity_type=entity_type,
                        text=original_text,
                        location=entity_location,
                        extraction_method="regex",
                        metadata={
                            "offset_scope": (
                                "document"
                                if location.start_offset is not None
                                else "source_block_or_cell"
                            )
                        }
                    )
                )

        return entities

    def extract(
        self,
        document: ParsedDocument
    ) -> ExtractionResult:

        result = ExtractionResult(
            file_name=document.file_name,
            file_hash=document.file_hash,
            detected_format=document.detected_format,
            status=document.status,
            warnings=list(document.warnings),
            errors=list(document.errors)
        )

        if document.status == "failed":
            return result

        # Extract from original text blocks.
        for block in document.text_blocks:

            result.entities.extend(
                self.extract_text(
                    text=block.text,
                    location=block.location,
                    file_hash=document.file_hash
                )
            )

        # Word and HTML tables are stored separately from
        # their text blocks. PDF tables may overlap with them.
        if document.detected_format in {"docx", "html"}:

            for table in document.tables:

                for cell in table.cells:

                    if not cell.text.strip():
                        continue

                    result.entities.extend(
                        self.extract_text(
                            text=cell.text,
                            location=cell.location,
                            file_hash=document.file_hash
                        )
                    )

        result.metadata["entity_count"] = len(
            result.entities
        )

        result.metadata["extraction_engine"] = (
            "rule_based_v1"
        )

        result.metadata["pdf_table_context_applied"] = False

        return result

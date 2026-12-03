
import re

from dataclasses import replace

from ..models import (
    ParsedDocument,
    TextBlock,
)

from ..preprocessing.persian import PersianNormalizer

from .models import (
    EntityType,
    ExtractedEntity,
    ExtractionResult,
)

from .contextual_extractor import ContextualExtractor


class NamedEntityExtractor(ContextualExtractor):
    """
    Rule-based named entity extraction for Persian
    corporate disclosures and legal notices.

    Original source evidence is preserved.
    """

    LEGAL_FORM = (
        r"(?:شرکت\s+)?"
        r"(?:سهامی\s+(?:خاص|عام)|"
        r"با\s+مسئولیت\s+محدود)"
    )

    NAME_WORD = r"[\u0621-\u063a\u0641-\u064a\u067e\u0686\u0698\u06a9\u06af\u06cc]+"

    COMPANY_HEADER = re.compile(
        r"آگهی\s+تغییرات\s+شرکت\s+"
        rf"(?:{LEGAL_FORM}\s+)?"
        r"(?P<name>.+?)"
        r"(?="
        rf"\s+{LEGAL_FORM}"
        r"|\s+(?:به\s+)?شماره\s*ثبت"
        r"|\s+(?:به\s+)?شناسه\s*ملی"
        r")"
    )

    PERSON_WITH_TITLE = re.compile(
        r"(?:آقای|خانم)\s+"
        r"(?P<name>"
        rf"{NAME_WORD}"
        rf"(?:\s+{NAME_WORD}){{1,5}}?"
        r")"
        r"\s*"
        r"(?="
        r"(?:به\s*|با\s*)?"
        r"(?:شماره\s*ملی|کد\s*ملی|"
        r"ک\s*\.?\s*م\.?)"
        r"\s*[:=]?\s*[0-9]{10}"
        r"(?![0-9])"
        r")"
    )

    PERSON_WITHOUT_TITLE = re.compile(
        r"(?:^|[:،,]|(?<!\S)و\s+)"
        r"\s*"
        r"(?P<name>"
        rf"{NAME_WORD}"
        rf"(?:\s+{NAME_WORD}){{1,4}}?"
        r")"
        r"\s+"
        r"(?:با\s*|به\s*)?"
        r"(?:کد\s*ملی|شماره\s*ملی)"
        r"\s*[:=]?\s*"
        r"[0-9]{10}(?![0-9])"
    )

    REPRESENTED_ORGANISATION = re.compile(
        r"(?:"
        r"به\s+نمایندگی\s*(?:از\s+)?"
        r"|نماینده\s+"
        r")"
        r"(?P<name>.+?)"
        r"(?="
        r"\s*\("
        r"|\s+(?:به\s+)?شناسه\s*ملی"
        r"|\s+(?:به\s+)?شماره\s*ملی"
        r"|\s+به\s*سمت"
        r"|\s+کد\s*ملی"
        r"|\s+(?:نایب\s+)?رئیس"
        r"|\s+رییس"
        r")"
    )

    AUDITOR_ORGANISATION = re.compile(
        r"(?P<name>"
        r"(?:موسسه|مؤسسه)\s+حسابرسی\s+"
        r".+?"
        r")"
        r"(?="
        r"\s+(?:به\s+)?شناسه\s*ملی"
        r"|\s+ش\s*\.?\s*م\.?"
        r"\s*[0-9]{11}"
        r")"
    )

    REGULATOR = re.compile(
        r"(?P<name>سازمان\s+بورس\s+و\s+اوراق\s+بهادار)"
    )

    REGISTRAR = re.compile(
        r"(?P<name>"
        r"اداره\s+ثبت\s+شرکت\s*ها\s+و\s+"
        r"(?:موسسات|مؤسسات)\s+غیر\s*تجاری"
        r")"
    )

    NEWSPAPER = re.compile(
        r"روزنامه\s+"
        r"(?:کثیرالانتشار\s+)?"
        r"(?P<name>.+?)"
        r"(?="
        r"\s+جهت\s+درج"
        r"|\s+به\s*عنوان\s+روزنامه"
        r")"
    )

    DOCX_COMPANY = re.compile(
        r"(?P<name>شرکت\s+.+?)"
        r"(?="
        r"\s*\((?:با\s+مسئولیت\s+محدود"
        r"|سهامی\s+عام|سهامی\s+خاص)\)"
        r")"
    )

    PDF_COMPANY_COLON = re.compile(
        r"^(?P<name>"
        rf"{NAME_WORD}"
        rf"(?:\s+{NAME_WORD}){{1,10}}?"
        r"\s+شرکت"
        r")\s*:\s*شرکت"
    )

    PDF_COMPANY_DASH = re.compile(
        r"نماد\s*-\s*"
        r"(?P<name>"
        rf"{NAME_WORD}"
        rf"(?:\s+{NAME_WORD}){{1,10}}?"
        r"\s+شرکت"
        r")"
    )

    def make_text_entity(
        self,
        document: ParsedDocument,
        block: TextBlock,
        normalized,
        start: int,
        end: int,
        entity_type: EntityType,
        method: str,
        metadata: dict | None = None
    ) -> ExtractedEntity:

        original_start, original_end = (
            normalized.original_span(start, end)
        )

        raw = block.text[
            original_start:original_end
        ]

        base_offset = block.location.start_offset or 0

        location = replace(
            block.location,
            start_offset=base_offset + original_start,
            end_offset=base_offset + original_end
        )

        context = {
            "offset_scope": (
                "document"
                if block.location.start_offset is not None
                else "source_block_or_cell"
            )
        }

        if metadata:
            context.update(metadata)

        return ExtractedEntity(
            entity_id=self.generate_entity_id(
                document.file_hash,
                entity_type,
                raw,
                location
            ),
            entity_type=entity_type,
            text=raw,
            location=location,
            extraction_method=method,
            metadata=context
        )

    @staticmethod
    def valid_name(
        name: str,
        entity_type: EntityType
    ) -> bool:

        if not name.strip():
            return False

        if re.search(r"[0-9]", name):
            return False

        if len(name) > 180:
            return False

        if entity_type == EntityType.PERSON:

            invalid_words = {
                "آقای",
                "خانم",
                "شرکت",
                "مدیرعامل",
                "مدیر",
                "عضو",
                "هیات",
                "هیئت",
                "سمت",
                "رئیس",
                "رییس",
                "نماینده",
                "گردیدند",
                "تصمیمات",
                "ملی",
                "کد",
                "شماره",
            }

            words = name.split()

            if not 2 <= len(words) <= 6:
                return False

            if any(
                word in invalid_words
                for word in words
            ):
                return False

        return True

    def apply_pattern(
        self,
        document: ParsedDocument,
        block: TextBlock,
        pattern,
        entity_type: EntityType,
        method: str,
        metadata: dict | None = None
    ) -> list[ExtractedEntity]:

        normalized = PersianNormalizer.normalize(
            block.text
        )

        entities = []

        for match in pattern.finditer(normalized.text):

            start, end = match.span("name")

            while start < end and normalized.text[start].isspace():
                start += 1

            while end > start and normalized.text[end - 1].isspace():
                end -= 1

            candidate = normalized.text[start:end]

            if not self.valid_name(
                candidate,
                entity_type
            ):
                continue

            entities.append(
                self.make_text_entity(
                    document=document,
                    block=block,
                    normalized=normalized,
                    start=start,
                    end=end,
                    entity_type=entity_type,
                    method=method,
                    metadata=metadata
                )
            )

        return entities

    def extract_txt_names(
        self,
        document: ParsedDocument
    ) -> list[ExtractedEntity]:

        entities = []

        rules = (
            (
                self.COMPANY_HEADER,
                EntityType.ORGANISATION,
                "legal_company_header",
                {"document_subject_candidate": True}
            ),
            (
                self.PERSON_WITH_TITLE,
                EntityType.PERSON,
                "person_title_identifier",
                {}
            ),
            (
                self.PERSON_WITHOUT_TITLE,
                EntityType.PERSON,
                "person_identifier_context",
                {}
            ),
            (
                self.REPRESENTED_ORGANISATION,
                EntityType.ORGANISATION,
                "representation_context",
                {}
            ),
            (
                self.AUDITOR_ORGANISATION,
                EntityType.ORGANISATION,
                "auditor_context",
                {}
            ),
            (
                self.REGULATOR,
                EntityType.ORGANISATION,
                "regulator_context",
                {}
            ),
            (
                self.REGISTRAR,
                EntityType.ORGANISATION,
                "registrar_context",
                {}
            ),
            (
                self.NEWSPAPER,
                EntityType.ORGANISATION,
                "newspaper_context",
                {}
            ),
        )

        for block in document.text_blocks:

            for pattern, kind, method, metadata in rules:

                entities.extend(
                    self.apply_pattern(
                        document,
                        block,
                        pattern,
                        kind,
                        method,
                        metadata
                    )
                )

        return entities

    def extract_docx_names(
        self,
        document: ParsedDocument
    ) -> list[ExtractedEntity]:

        entities = []

        for block in document.text_blocks:

            entities.extend(
                self.apply_pattern(
                    document,
                    block,
                    self.DOCX_COMPANY,
                    EntityType.ORGANISATION,
                    "docx_company_legal_form"
                )
            )

        return entities

    def extract_pdf_names(
        self,
        document: ParsedDocument
    ) -> list[ExtractedEntity]:

        entities = []

        for block in document.text_blocks[:5]:

            for pattern in (
                self.PDF_COMPANY_COLON,
                self.PDF_COMPANY_DASH
            ):

                entities.extend(
                    self.apply_pattern(
                        document,
                        block,
                        pattern,
                        EntityType.ORGANISATION,
                        "pdf_company_header",
                        {
                            "reading_order": "reversed_words",
                            "document_subject_candidate": True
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

        if document.detected_format == "txt":

            result.entities.extend(
                self.extract_txt_names(document)
            )

        elif document.detected_format == "docx":

            result.entities.extend(
                self.extract_docx_names(document)
            )

        elif document.detected_format == "pdf":

            result.entities.extend(
                self.extract_pdf_names(document)
            )

        unique = {}

        for entity in result.entities:

            unique.setdefault(
                entity.entity_id,
                entity
            )

        result.entities = list(unique.values())

        result.metadata.update({
            "entity_count": len(result.entities),
            "extraction_engine": "named_entity_v3"
        })

        return result


import hashlib
import json
import re

from collections import defaultdict
from dataclasses import asdict, replace

from ..preprocessing.persian import PersianNormalizer
from ..preprocessing.pdf_text import PDFTextInterpreter

from .models import EntityType, ExtractedRelationship
from .refined_extractor import RefinedExtractor


class RelationshipExtractor(RefinedExtractor):
    """
    Extract evidence-backed relationships from
    corporate notices and structured PDF tables.
    """

    ROLE_PATTERN = re.compile(
        r"نایب\s*(?:رئیس|رییس)"
        r"(?:\s*(?:هیئت|هیات)\s*مدیره)?"
        r"|(?:رئیس|رییس)\s*(?:هیئت|هیات)\s*مدیره"
        r"|عضو\s*(?:اصلی\s*)?(?:هیئت|هیات)\s*مدیره"
        r"|مدیر\s*عامل"
        r"|بازرس\s*علی\s*البدل"
        r"|بازرس\s*اصلی"
        r"|حسابرس\s*مستقل"
    )

    CLAUSE_END = re.compile(
        r"کلیه\s+"
        r"|انتخاب\s*(?:گردیدند|شدند)"
        r"|دارای\s+اعتبار"
    )

    @staticmethod
    def normalize(value):

        return PersianNormalizer.normalize(value).text

    @staticmethod
    def readable(entity):

        order = entity.metadata.get("reading_order")

        if order == "visual_rtl":

            return PDFTextInterpreter.reverse_visual_text(
                entity.text
            )

        value = PersianNormalizer.normalize(
            entity.text
        ).text

        if order == "reversed_words":

            return " ".join(
                reversed(value.split())
            )

        return value

    @staticmethod
    def same_block(entity, block):

        a = entity.location
        b = block.location

        return (
            a.file_name == b.file_name
            and a.page == b.page
            and a.paragraph == b.paragraph
            and a.section == b.section
            and a.table == b.table
        )

    @staticmethod
    def ordered(entities):

        return sorted(
            entities,
            key=lambda e: (
                e.location.start_offset
                if e.location.start_offset is not None
                else -1
            )
        )

    def make_relationship(
        self,
        source,
        target,
        kind,
        evidence,
        location,
        role=None,
        date=None,
        metadata=None
    ):

        payload = {
            "source": source.entity_id,
            "target": target.entity_id,
            "type": kind,
            "role": role,
            "location": asdict(location),
            "evidence": evidence,
            "date": date.entity_id if date else None
        }

        identifier = hashlib.sha256(
            json.dumps(
                payload,
                sort_keys=True,
                ensure_ascii=False
            ).encode("utf-8")
        ).hexdigest()

        return ExtractedRelationship(
            relationship_id=identifier,
            source_entity_id=source.entity_id,
            target_entity_id=target.entity_id,
            relationship_type=kind,
            evidence_text=evidence,
            location=location,
            role=role,
            date_entity_id=(
                date.entity_id
                if date else None
            ),
            metadata=metadata or {}
        )

    def get_subject(self, result):

        candidates = [
            entity
            for entity in result.entities
            if entity.entity_type == EntityType.ORGANISATION
            and entity.metadata.get(
                "document_subject_candidate"
            )
        ]

        if not candidates:
            return None

        return candidates[0]

    def meeting_date(self, block, entities):

        dates = self.ordered([
            entity
            for entity in entities
            if entity.entity_type == EntityType.DATE
        ])

        base = block.location.start_offset or 0

        for date in dates:

            offset = date.location.start_offset - base

            context = self.normalize(
                block.text[max(0, offset - 150):offset]
            )

            if re.search(
                r"صورت\s*جلسه.*?مورخ\s*$",
                context
            ):

                return date

        return None

    def identity_relationship(
        self,
        source,
        identifier,
        document,
        kind
    ):

        # Both source mentions remain independently
        # available in the raw extraction result.
        return self.make_relationship(
            source,
            identifier,
            kind,
            identifier.text,
            identifier.location,
            metadata={
                "method": "identifier_association",
                "source_location": asdict(
                    source.location
                ),
                "identifier_location": asdict(
                    identifier.location
                )
            }
        )

    def extract_text_relationships(
        self,
        document,
        result
    ):

        relationships = []

        subject = self.get_subject(result)

        if subject is None:
            return relationships

        for block in document.text_blocks:

            entities = self.ordered([
                entity
                for entity in result.entities
                if self.same_block(entity, block)
            ])

            base = block.location.start_offset or 0

            people = [
                entity
                for entity in entities
                if entity.entity_type == EntityType.PERSON
            ]

            organisations = [
                entity
                for entity in entities
                if entity.entity_type == EntityType.ORGANISATION
            ]

            codes = [
                entity
                for entity in entities
                if entity.entity_type == EntityType.NATIONAL_CODE
            ]

            corporate_ids = [
                entity
                for entity in entities
                if entity.entity_type == EntityType.NATIONAL_ID
            ]

            date = self.meeting_date(
                block,
                entities
            )

            # Associate identifiers with explicitly
            # delimited organisation mentions.
            for organisation in organisations:

                method = organisation.extraction_method

                if method not in {
                    "legal_company_header",
                    "representation_context",
                    "auditor_context"
                }:
                    continue

                start = organisation.location.end_offset

                candidates = [
                    item
                    for item in corporate_ids
                    if item.location.start_offset >= start
                    and item.location.start_offset - start <= 120
                ]

                if not candidates:
                    continue

                identifier = candidates[0]

                between = block.text[
                    start - base:
                    identifier.location.start_offset - base
                ]

                between = self.normalize(between)

                if not re.fullmatch(
                    r"\s*(?:\([^)]*\)\s*)?"
                    r"(?:(?:شرکت\s+)?سهامی\s+"
                    r"(?:خاص|عام)\s*)?"
                    r"(?:(?:به\s+)?شماره\s*ثبت"
                    r"\s*[0-9]+\s*و?\s*)?"
                    r"(?:به\s*)?"
                    r"(?:شناسه\s*ملی|شماره\s*ملی"
                    r"|ش\s*\.?\s*م\.?)"
                    r"\s*[:=]?\s*",
                    between
                ):
                    continue

                relationships.append(
                    self.identity_relationship(
                        organisation,
                        identifier,
                        document,
                        "has_national_id"
                    )
                )

            for index, person in enumerate(people):

                start = person.location.start_offset - base

                if index + 1 < len(people):

                    end = (
                        people[index + 1].location.start_offset
                        - base
                    )

                else:

                    end = len(block.text)

                raw_clause = block.text[start:end]

                normalized = PersianNormalizer.normalize(
                    raw_clause
                )

                stop = self.CLAUSE_END.search(
                    normalized.text
                )

                if stop and stop.start() > 0:

                    _, raw_end = normalized.original_span(
                        0,
                        stop.start()
                    )

                    raw_clause = raw_clause[:raw_end]
                    end = start + raw_end

                absolute_start = base + start
                absolute_end = base + end

                person_codes = [
                    item
                    for item in codes
                    if (
                        item.location.start_offset
                        >= person.location.end_offset
                    )
                    and (
                        item.location.end_offset
                        <= absolute_end
                    )
                    and (
                        item.location.start_offset
                        - person.location.end_offset
                        <= 35
                    )
                ]

                if person_codes:

                    relationships.append(
                        self.identity_relationship(
                            person,
                            person_codes[0],
                            document,
                            "has_national_code"
                        )
                    )

                clause_location = replace(
                    block.location,
                    start_offset=absolute_start,
                    end_offset=absolute_end
                )

                roles = self.ROLE_PATTERN.finditer(
                    self.normalize(raw_clause)
                )

                for match in roles:

                    role = match.group()

                    relationships.append(
                        self.make_relationship(
                            person,
                            subject,
                            "holds_position",
                            raw_clause,
                            clause_location,
                            role=role,
                            date=date,
                            metadata={
                                "method": "person_clause_role",
                                "offset_scope": "document"
                            }
                        )
                    )

                represented = [
                    organisation
                    for organisation in organisations
                    if organisation.extraction_method
                    == "representation_context"
                    and organisation.location.start_offset
                    >= absolute_start
                    and organisation.location.end_offset
                    <= absolute_end
                ]

                for organisation in represented:

                    relationships.append(
                        self.make_relationship(
                            person,
                            organisation,
                            "represents",
                            raw_clause,
                            clause_location,
                            role="نماینده",
                            date=date,
                            metadata={
                                "method": "representation_clause",
                                "offset_scope": "document"
                            }
                        )
                    )

            # Audit relationships require a nearby,
            # explicitly stated auditor role.
            for organisation in organisations:

                if organisation.extraction_method != "auditor_context":
                    continue

                start = organisation.location.start_offset - base
                end = min(
                    len(block.text),
                    organisation.location.end_offset
                    - base + 100
                )

                raw = block.text[start:end]

                match = re.search(
                    r"بازرس\s*(?:اصلی|علی\s*البدل)",
                    self.normalize(raw)
                )

                if match is None:
                    continue

                normalized = PersianNormalizer.normalize(raw)

                _, raw_end = normalized.original_span(
                    0,
                    match.end()
                )

                evidence = raw[:raw_end]

                location = replace(
                    block.location,
                    start_offset=base + start,
                    end_offset=base + start + raw_end
                )

                relationships.append(
                    self.make_relationship(
                        organisation,
                        subject,
                        "audits",
                        evidence,
                        location,
                        role=match.group(),
                        date=date,
                        metadata={
                            "method": "auditor_clause",
                            "offset_scope": "document"
                        }
                    )
                )

        return relationships

    def extract_pdf_relationships(
        self,
        document,
        result
    ):

        relationships = []

        subject = self.get_subject(result)

        if subject is None:
            return relationships

        groups = defaultdict(list)

        for entity in result.entities:

            if entity.location.table is None:
                continue

            key = (
                entity.location.page,
                entity.location.table,
                entity.location.row
            )

            groups[key].append(entity)

        tables = {
            (
                table.location.page,
                table.table_id
            ): table
            for table in document.tables
        }

        for key, entities in groups.items():

            people = [
                e for e in entities
                if e.entity_type == EntityType.PERSON
            ]

            organisations = [
                e for e in entities
                if e.entity_type == EntityType.ORGANISATION
            ]

            codes = [
                e for e in entities
                if e.entity_type == EntityType.NATIONAL_CODE
            ]

            identifiers = [
                e for e in entities
                if e.entity_type == EntityType.NATIONAL_ID
            ]

            if len(people) != 1:
                continue

            person = people[0]

            if len(codes) == 1:

                relationships.append(
                    self.identity_relationship(
                        person,
                        codes[0],
                        document,
                        "has_national_code"
                    )
                )

            if person.extraction_method == "board_table_row_context":

                if (
                    len(organisations) == 1
                    and len(identifiers) == 1
                ):

                    organisation = organisations[0]

                    relationships.append(
                        self.identity_relationship(
                            organisation,
                            identifiers[0],
                            document,
                            "has_national_id"
                        )
                    )

                    relationships.append(
                        self.make_relationship(
                            person,
                            organisation,
                            "represents",
                            person.text,
                            person.location,
                            role="نماینده",
                            metadata={
                                "method": "board_table_context",
                                "target_location": asdict(
                                    organisation.location
                                ),
                                "temporal_status": "unspecified"
                            }
                        )
                    )

                table = tables.get(
                    (key[0], key[1])
                )

                if table is None:
                    continue

                role_column = person.location.column - 2

                for cell in table.cells:

                    if cell.location.row != key[2]:
                        continue

                    if cell.location.column != role_column:
                        continue

                    role = PDFTextInterpreter.interpret(
                        cell.text,
                        person.metadata.get(
                            "reading_order"
                        ) == "visual_rtl"
                    )

                    if not self.ROLE_PATTERN.fullmatch(role):
                        continue

                    relationships.append(
                        self.make_relationship(
                            person,
                            subject,
                            "holds_position",
                            cell.text,
                            replace(
                                cell.location,
                                start_offset=0,
                                end_offset=len(cell.text)
                            ),
                            role=role,
                            metadata={
                                "method": "board_table_role",
                                "person_location": asdict(
                                    person.location
                                ),
                                "temporal_status": "unspecified"
                            }
                        )
                    )

            elif person.extraction_method == "table_header_context":

                header = person.metadata.get(
                    "header_evidence",
                    ""
                )

                header = PDFTextInterpreter.interpret(
                    header,
                    person.metadata.get(
                        "reading_order"
                    ) == "visual_rtl"
                )

                if "نام مدیرعامل" not in header:
                    continue

                dates = [
                    e for e in result.entities
                    if e.entity_type == EntityType.DATE
                ]

                date = (
                    dates[0]
                    if len(dates) == 1
                    else None
                )

                relationships.append(
                    self.make_relationship(
                        person,
                        subject,
                        "holds_position",
                        person.text,
                        person.location,
                        role="مدیرعامل",
                        date=date,
                        metadata={
                            "method": "ceo_table_header",
                            "header_evidence": (
                                person.metadata.get(
                                    "header_evidence"
                                )
                            ),
                            "header_table": (
                                person.metadata.get(
                                    "header_table"
                                )
                            ),
                            "header_row": (
                                person.metadata.get(
                                    "header_row"
                                )
                            ),
                            "header_column": (
                                person.metadata.get(
                                    "header_column"
                                )
                            )
                        }
                    )
                )

        return relationships

    def extract(self, document):

        result = super().extract(document)

        if document.status == "failed":
            return result

        if document.detected_format == "txt":

            result.relationships.extend(
                self.extract_text_relationships(
                    document,
                    result
                )
            )

        elif document.detected_format == "pdf":

            result.relationships.extend(
                self.extract_pdf_relationships(
                    document,
                    result
                )
            )

        unique = {}

        for relationship in result.relationships:

            unique.setdefault(
                relationship.relationship_id,
                relationship
            )

        result.relationships = list(unique.values())

        result.metadata.update({
            "extraction_engine": "relationship_v5",
            "entity_count": len(result.entities),
            "relationship_count": len(
                result.relationships
            )
        })

        return result

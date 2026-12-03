
import hashlib
import re

from collections import defaultdict

from ..preprocessing.persian import PersianNormalizer
from ..preprocessing.pdf_text import PDFTextInterpreter


class EntityResolver:
    """
    Resolve raw entity mentions into canonical identities.

    Resolution is identifier-first, deterministic,
    conservative, and independent of document parsing.
    """

    SUPPORTED_TYPES = {
        "person",
        "organisation",
    }

    @staticmethod
    def normalize(text):

        return PersianNormalizer.normalize(text).text

    @classmethod
    def readable(cls, entity):

        text = entity["text"]

        order = entity.get(
            "metadata", {}
        ).get("reading_order")

        if order == "visual_rtl":

            return PDFTextInterpreter.reverse_visual_text(
                text
            )

        value = cls.normalize(text)

        if order == "reversed_words":

            return " ".join(
                reversed(value.split())
            )

        return value

    @classmethod
    def name_key(cls, name, entity_type):

        value = cls.normalize(name)

        value = value.replace("أ", "ا")
        value = value.replace("ؤ", "و")
        value = value.replace("ۀ", "ه")

        value = value.strip(" :،,.;()")

        if entity_type == "organisation":

            value = re.sub(
                r"^شرکت\s+",
                "",
                value
            )

            value = re.sub(
                r"\s+(?:سهامی\s+(?:عام|خاص)"
                r"|با\s+مسئولیت\s+محدود)$",
                "",
                value
            )

        return re.sub(
            r"\s+",
            " ",
            value
        ).strip()

    @staticmethod
    def stable_id(*parts):

        value = "|".join(
            str(part)
            for part in parts
        )

        return hashlib.sha256(
            value.encode("utf-8")
        ).hexdigest()

    @classmethod
    def normalize_date(cls, value):

        if not value:
            return None

        value = cls.normalize(value)

        parts = re.split(
            r"\s*[/.-]\s*",
            value
        )

        if len(parts) != 3:
            return None

        if not all(
            part.isdigit()
            for part in parts
        ):
            return None

        first, second, third = parts

        if len(first) == 4:

            year = int(first)
            month = int(second)
            day = int(third)

        elif len(third) == 4:

            year = int(third)
            month = int(second)
            day = int(first)

        elif (
            len(third) == 2
            and 80 <= int(third) <= 99
        ):

            year = 1300 + int(third)
            month = int(second)
            day = int(first)

        else:

            # Ambiguous short dates are not guessed.
            return None

        if not 1300 <= year <= 1499:
            return None

        if not 1 <= month <= 12:
            return None

        max_day = (
            31 if month <= 6 else 30
        )

        if not 1 <= day <= max_day:
            return None

        return f"{year:04d}/{month:02d}/{day:02d}"

    @classmethod
    def normalize_role(cls, role):

        if not role:
            return ""

        value = cls.normalize(role)

        value = value.replace(
            "هیات",
            "هیئت"
        )

        value = value.replace(
            "رییس",
            "رئیس"
        )

        value = value.replace(
            "مدیر عامل",
            "مدیرعامل"
        )

        return value

    def resolve(self, payloads):

        mentions = {}

        raw_relationships = []

        warnings = []

        for payload in payloads:

            filename = payload["file_name"]

            result = payload["raw_extraction"]

            for entity in result["entities"]:

                mention_id = entity["entity_id"]

                if mention_id in mentions:

                    raise ValueError(
                        f"Duplicate mention ID: {mention_id}"
                    )

                mentions[mention_id] = {
                    **entity,
                    "source_file": filename
                }

            for relationship in result["relationships"]:

                raw_relationships.append({
                    **relationship,
                    "source_file": filename
                })

        # Collect directly associated identifiers.
        identifier_claims = defaultdict(set)

        for relation in raw_relationships:

            relation_type = relation[
                "relationship_type"
            ]

            if relation_type not in {
                "has_national_id",
                "has_national_code"
            }:
                continue

            source = mentions[
                relation["source_entity_id"]
            ]

            target = mentions[
                relation["target_entity_id"]
            ]

            expected_source = (
                "organisation"
                if relation_type == "has_national_id"
                else "person"
            )

            expected_target = (
                "national_id"
                if relation_type == "has_national_id"
                else "national_code"
            )

            if (
                source["type"] != expected_source
                or target["type"] != expected_target
            ):

                warnings.append(
                    "Invalid identifier association: "
                    + relation["relationship_id"]
                )

                continue

            identifier = self.normalize(
                target["text"]
            )

            expected_length = (
                11 if expected_source == "organisation"
                else 10
            )

            if not re.fullmatch(
                rf"[0-9]{{{expected_length}}}",
                identifier
            ):

                warnings.append(
                    "Invalid identifier format: "
                    + relation["relationship_id"]
                )

                continue

            identifier_claims[
                source["entity_id"]
            ].add(identifier)

        explicit_identifiers = {}

        for mention_id, claims in identifier_claims.items():

            if len(claims) == 1:

                explicit_identifiers[
                    mention_id
                ] = next(iter(claims))

            else:

                warnings.append(
                    f"Conflicting identifiers for {mention_id}"
                )

        # Build a name index from explicitly identified
        # organisations only.
        organisation_index = defaultdict(set)

        prepared = {}

        for mention_id, mention in mentions.items():

            entity_type = mention["type"]

            if entity_type not in self.SUPPORTED_TYPES:
                continue

            readable = self.readable(mention)

            key = self.name_key(
                readable,
                entity_type
            )

            prepared[mention_id] = {
                "name": readable,
                "name_key": key,
                "type": entity_type,
            }

            identifier = explicit_identifiers.get(
                mention_id
            )

            if (
                entity_type == "organisation"
                and identifier
            ):

                organisation_index[key].add(
                    identifier
                )

        canonical_entities = {}

        mention_mapping = {}

        for mention_id, info in prepared.items():

            mention = mentions[mention_id]

            entity_type = info["type"]

            identifier = explicit_identifiers.get(
                mention_id
            )

            key = info["name_key"]

            method = "explicit_identifier"

            if len(
                identifier_claims.get(
                    mention_id,
                    set()
                )
            ) > 1:

                identifier = None

                canonical_id = self.stable_id(
                    entity_type,
                    "conflict",
                    mention_id
                )

                method = "identifier_conflict"

            elif identifier:

                canonical_id = self.stable_id(
                    entity_type,
                    "identifier",
                    identifier
                )

            elif entity_type == "organisation":

                candidates = organisation_index.get(
                    key,
                    set()
                )

                if len(candidates) == 1:

                    identifier = next(
                        iter(candidates)
                    )

                    canonical_id = self.stable_id(
                        entity_type,
                        "identifier",
                        identifier
                    )

                    method = "unique_exact_name_match"

                elif len(candidates) > 1:

                    canonical_id = self.stable_id(
                        entity_type,
                        "ambiguous_name",
                        mention_id
                    )

                    method = "ambiguous_name"

                    warnings.append(
                        f"Ambiguous organisation: {info['name']}"
                    )

                elif key:

                    canonical_id = self.stable_id(
                        entity_type,
                        "normalized_name",
                        key
                    )

                    method = "name_only_unverified"

                else:

                    canonical_id = self.stable_id(
                        entity_type,
                        "unresolved",
                        mention_id
                    )

                    method = "unresolved"

            else:

                # Never merge unidentified people merely
                # because their names are identical.
                canonical_id = self.stable_id(
                    entity_type,
                    "unresolved",
                    mention_id
                )

                method = "unresolved_person"

            if canonical_id not in canonical_entities:

                canonical_entities[canonical_id] = {
                    "canonical_id": canonical_id,
                    "type": entity_type,
                    "name": info["name"],
                    "identifier": identifier,
                    "aliases": set(),
                    "mention_count": 0,
                    "resolution_methods": set(),
                    "_name_candidates": []
                }

            record = canonical_entities[
                canonical_id
            ]

            record["aliases"].add(
                info["name"]
            )

            record["mention_count"] += 1

            record["resolution_methods"].add(
                method
            )

            record["_name_candidates"].append((
                0 if method == "explicit_identifier" else 1,
                info["name"]
            ))

            mention_mapping[mention_id] = {
                "canonical_id": canonical_id,
                "resolution_method": method
            }

        # Deterministic display name selection.
        for record in canonical_entities.values():

            candidates = sorted(
                record.pop("_name_candidates"),
                key=lambda item: (
                    item[0],
                    -len(item[1]),
                    item[1]
                )
            )

            record["name"] = candidates[0][1]

            record["aliases"] = sorted(
                record["aliases"]
            )

            record["resolution_methods"] = sorted(
                record["resolution_methods"]
            )

        # Convert raw relations into canonical relations.
        # Identifier associations remain in raw storage.
        resolved_relationships = {}

        relation_evidence = []

        for relation in raw_relationships:

            kind = relation[
                "relationship_type"
            ]

            if kind in {
                "has_national_id",
                "has_national_code"
            }:
                continue

            source_id = relation[
                "source_entity_id"
            ]

            target_id = relation[
                "target_entity_id"
            ]

            if (
                source_id not in mention_mapping
                or target_id not in mention_mapping
            ):

                warnings.append(
                    "Unresolved relationship: "
                    + relation["relationship_id"]
                )

                continue

            source = mention_mapping[
                source_id
            ]["canonical_id"]

            target = mention_mapping[
                target_id
            ]["canonical_id"]

            role = self.normalize_role(
                relation.get("role")
            )

            date_entity = mentions.get(
                relation.get("date_entity_id")
            )

            date_raw = (
                date_entity["text"]
                if date_entity else None
            )

            date_normalized = self.normalize_date(
                date_raw
            )

            # Include the source file to preserve separate
            # historical observations across documents.
            relationship_id = self.stable_id(
                source,
                target,
                kind,
                role,
                date_normalized or date_raw or "",
                relation["source_file"]
            )

            resolved_relationships[
                relationship_id
            ] = {
                "relationship_id": relationship_id,
                "source_id": source,
                "target_id": target,
                "relationship_type": kind,
                "role": role,
                "date_raw": date_raw,
                "date_normalized": date_normalized,
                "source_file": relation["source_file"]
            }

            relation_evidence.append({
                "relationship_id": relationship_id,
                "raw_relationship_id": (
                    relation["relationship_id"]
                )
            })

        return {
            "entities": list(
                canonical_entities.values()
            ),
            "mentions": list(
                mentions.values()
            ),
            "mention_mapping": mention_mapping,
            "relationships": list(
                resolved_relationships.values()
            ),
            "raw_relationships": raw_relationships,
            "relationship_evidence": relation_evidence,
            "warnings": warnings
        }

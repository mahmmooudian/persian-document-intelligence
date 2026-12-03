
from dataclasses import dataclass, field, asdict
from enum import Enum
from typing import Any

from ..models import SourceLocation


class EntityType(str, Enum):
    """Supported information extraction categories."""

    ORGANISATION = "organisation"
    PERSON = "person"
    DATE = "date"
    AMOUNT = "amount"

    NATIONAL_ID = "national_id"
    NATIONAL_CODE = "national_code"
    REGISTRATION_NUMBER = "registration_number"

    ROLE = "role"
    PERCENTAGE = "percentage"
    SHARE_COUNT = "share_count"


@dataclass
class ExtractedEntity:
    """An entity mention with its original source evidence."""

    entity_id: str
    entity_type: EntityType
    text: str
    location: SourceLocation
    extraction_method: str

    metadata: dict[str, Any] = field(
        default_factory=dict
    )

    def to_dict(self) -> dict[str, Any]:

        result = asdict(self)

        result["type"] = self.entity_type.value

        del result["entity_type"]

        return result


@dataclass
class ExtractedRelationship:
    """An evidence-backed relationship between entity mentions."""

    relationship_id: str

    source_entity_id: str
    target_entity_id: str

    relationship_type: str
    evidence_text: str

    location: SourceLocation

    role: str | None = None
    date_entity_id: str | None = None

    metadata: dict[str, Any] = field(
        default_factory=dict
    )

    def to_dict(self) -> dict[str, Any]:

        return asdict(self)


@dataclass
class ExtractionResult:
    """Raw information extracted from a single document."""

    file_name: str
    file_hash: str
    detected_format: str

    entities: list[ExtractedEntity] = field(
        default_factory=list
    )

    relationships: list[ExtractedRelationship] = field(
        default_factory=list
    )

    status: str = "success"

    warnings: list[str] = field(
        default_factory=list
    )

    errors: list[str] = field(
        default_factory=list
    )

    metadata: dict[str, Any] = field(
        default_factory=dict
    )

    def to_dict(self) -> dict[str, Any]:

        return {
            "file_name": self.file_name,
            "file_hash": self.file_hash,
            "detected_format": self.detected_format,
            "status": self.status,

            "entities": [
                entity.to_dict()
                for entity in self.entities
            ],

            "relationships": [
                relationship.to_dict()
                for relationship in self.relationships
            ],

            "warnings": self.warnings,
            "errors": self.errors,
            "metadata": self.metadata,
        }

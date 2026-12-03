
import re

from ..preprocessing.persian import PersianNormalizer

from .models import EntityType
from .named_entity_extractor import NamedEntityExtractor


class RefinedExtractor(NamedEntityExtractor):
    """
    Refine named entity extraction based on observed
    errors in the development corpus.
    """

    CORPORATE_NUMBER = re.compile(
        r"(?:شماره\s*ملی)"
        r"\s*[:=]?\s*"
        r"(?P<value>[0-9]{11})(?![0-9])"
    )

    REFINED_NEWSPAPER = re.compile(
        r"روزنامه\s+"
        r"(?:کثیرالانتشار\s+)?"
        r"(?P<name>.+?)"
        r"(?="
        r"\s+جهت\s+درج"
        r"|\s+به\s*عنوان\s+روزنامه"
        r")"
    )

    NOMINAL_AMOUNT = re.compile(
        r"(?<![0-9,.])"
        r"(?:[0-9]{1,3}(?:,[0-9]{3})+|[0-9]+)"
        r"\s*ریالی"
    )

    def extract(self, document):

        result = super().extract(document)

        if document.status == "failed":
            return result

        filtered = []

        for entity in result.entities:

            normalized = PersianNormalizer.normalize(
                entity.text
            ).text

            # Remove aggregate table labels incorrectly
            # classified as organisations.
            if entity.entity_type == EntityType.ORGANISATION:

                label = normalized.strip(": ")

                if label in {
                    "جمع",
                    "عمج",
                    "جمع کل",
                    "لک عمج"
                }:
                    continue

                # Newspaper mentions are re-extracted
                # using the refined boundary rule.
                if entity.extraction_method == "newspaper_context":
                    continue

            filtered.append(entity)

        result.entities = filtered

        if document.detected_format == "txt":

            for block in document.text_blocks:

                normalized = PersianNormalizer.normalize(
                    block.text
                )

                result.entities.extend(
                    self.apply_pattern(
                        document,
                        block,
                        self.REFINED_NEWSPAPER,
                        EntityType.ORGANISATION,
                        "refined_newspaper_context"
                    )
                )

                for match in self.CORPORATE_NUMBER.finditer(
                    normalized.text
                ):

                    start, end = match.span("value")

                    result.entities.append(
                        self.make_text_entity(
                            document,
                            block,
                            normalized,
                            start,
                            end,
                            EntityType.NATIONAL_ID,
                            "corporate_number_context"
                        )
                    )

                for match in self.NOMINAL_AMOUNT.finditer(
                    normalized.text
                ):

                    start, end = match.span()

                    result.entities.append(
                        self.make_text_entity(
                            document,
                            block,
                            normalized,
                            start,
                            end,
                            EntityType.AMOUNT,
                            "nominal_amount_context"
                        )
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
            "extraction_engine": "refined_entity_v4"
        })

        return result


from pathlib import Path
from collections import Counter

import pytest

from src.pdi.models import SourceLocation
from src.pdi.parsers.registry import ParserRegistry
from src.pdi.preprocessing.pdf_text import PDFTextInterpreter
from src.pdi.preprocessing.persian import PersianNormalizer

from src.pdi.extraction.models import EntityType
from src.pdi.extraction.scalar_extractor import ScalarExtractor
from src.pdi.extraction.contextual_extractor import ContextualExtractor


ROOT = Path(__file__).resolve().parents[1]
CORPUS = ROOT / "corpus"


@pytest.fixture(scope="module")
def documents():

    registry = ParserRegistry()

    return {
        document.file_name: document
        for document in registry.parse_directory(CORPUS)
    }


@pytest.fixture(scope="module")
def results(documents):

    extractor = ContextualExtractor()

    return {
        filename: extractor.extract(document)
        for filename, document in documents.items()
    }


@pytest.mark.parametrize(
    "original, expected",
    [
        ("یلنرق ریما", "امیر قرنلی"),
        ("یلم دک", "کد ملی"),
        ("ناماس کناب", "بانک سامان"),
        ("ماهس دادعت", "تعداد سهام"),
        ("0074788892", "0074788892"),
    ]
)
def test_pdf_visual_text(original, expected):

    assert PDFTextInterpreter.reverse_visual_text(
        original
    ) == expected


def test_scalar_date_extraction():

    entities = ScalarExtractor().extract_text(
        text="تاریخ ۱۴۰۳/۰۵/۱۳",
        location=SourceLocation(file_name="sample.txt"),
        file_hash="sample"
    )

    dates = [
        entity for entity in entities
        if entity.entity_type == EntityType.DATE
    ]

    assert len(dates) == 1
    assert dates[0].text == "۱۴۰۳/۰۵/۱۳"


def test_scalar_amount_extraction():

    entities = ScalarExtractor().extract_text(
        text="مبلغ ۲۵ میلیارد ریال",
        location=SourceLocation(file_name="sample.txt"),
        file_hash="sample"
    )

    amounts = [
        entity for entity in entities
        if entity.entity_type == EntityType.AMOUNT
    ]

    assert len(amounts) == 1
    assert amounts[0].text == "۲۵ میلیارد ریال"


def test_scalar_national_id():

    entities = ScalarExtractor().extract_text(
        text="شناسه ملی ۱۴۰۰۱۲۳۴۵۶۷",
        location=SourceLocation(file_name="sample.txt"),
        file_hash="sample"
    )

    identifiers = [
        entity for entity in entities
        if entity.entity_type == EntityType.NATIONAL_ID
    ]

    assert len(identifiers) == 1
    assert identifiers[0].text == "۱۴۰۰۱۲۳۴۵۶۷"


def test_scalar_national_code():

    entities = ScalarExtractor().extract_text(
        text="کد ملی ۰۰۱۲۳۴۵۶۷۸",
        location=SourceLocation(file_name="sample.txt"),
        file_hash="sample"
    )

    identifiers = [
        entity for entity in entities
        if entity.entity_type == EntityType.NATIONAL_CODE
    ]

    assert len(identifiers) == 1
    assert identifiers[0].text == "۰۰۱۲۳۴۵۶۷۸"


def test_scalar_source_offsets():

    original = "شرکت نمونه در تاریخ ۱۴۰۳/۰۵/۱۳"

    entities = ScalarExtractor().extract_text(
        text=original,
        location=SourceLocation(
            file_name="sample.txt",
            start_offset=0,
            end_offset=len(original)
        ),
        file_hash="sample"
    )

    assert entities

    for entity in entities:

        start = entity.location.start_offset
        end = entity.location.end_offset

        assert original[start:end] == entity.text


def test_corpus_extraction_count(results):

    assert len(results) == 20


def test_doc02_original_evidence(documents, results):

    document = documents["doc_02.txt"]
    result = results["doc_02.txt"]

    assert result.entities

    for entity in result.entities:

        start = entity.location.start_offset
        end = entity.location.end_offset

        assert document.raw_text[start:end] == entity.text


def test_doc16_ceo_extraction(results):

    result = results["doc_16.pdf"]

    people = [
        entity for entity in result.entities
        if entity.entity_type == EntityType.PERSON
    ]

    assert len(people) >= 1

    readable_names = [
        PDFTextInterpreter.reverse_visual_text(
            entity.text
        )
        for entity in people
    ]

    assert "امیر قرنلی" in readable_names


def test_doc16_national_code(results):

    result = results["doc_16.pdf"]

    codes = [
        PersianNormalizer.normalize(entity.text).text
        for entity in result.entities
        if entity.entity_type == EntityType.NATIONAL_CODE
    ]

    assert "0074788892" in codes


def test_doc17_reversed_amounts(results):

    result = results["doc_17.pdf"]

    amounts = [
        PersianNormalizer.normalize(entity.text).text
        for entity in result.entities
        if entity.entity_type == EntityType.AMOUNT
        and entity.extraction_method == "pdf_reversed_amount"
    ]

    assert len(amounts) >= 3

    for expected in (
        "5000000",
        "30,000,000",
        "25,000,000"
    ):

        assert any(
            expected in amount
            for amount in amounts
        )


def test_doc09_board_members(results):

    result = results["doc_09.pdf"]

    counts = Counter(
        entity.entity_type
        for entity in result.entities
        if entity.extraction_method == "board_table_row_context"
    )

    assert counts[EntityType.PERSON] == 7
    assert counts[EntityType.ORGANISATION] == 7
    assert counts[EntityType.NATIONAL_CODE] == 7
    assert counts[EntityType.NATIONAL_ID] == 7


def test_unprocessed_document(results):

    result = results["doc_08.pdf"]

    assert result.status == "partial"
    assert len(result.entities) == 0
    assert result.warnings


def test_unique_mention_identifiers(results):

    for result in results.values():

        identifiers = [
            entity.entity_id
            for entity in result.entities
        ]

        assert len(identifiers) == len(set(identifiers))


def test_deterministic_extraction(documents):

    extractor = ContextualExtractor()

    document = documents["doc_02.txt"]

    first = extractor.extract(document).to_dict()
    second = extractor.extract(document).to_dict()

    assert first == second


def test_extraction_serialization(results):

    import json

    for result in results.values():

        serialized = json.dumps(
            result.to_dict(),
            ensure_ascii=False
        )

        restored = json.loads(serialized)

        assert restored["file_name"] == result.file_name
        assert len(restored["entities"]) == len(result.entities)

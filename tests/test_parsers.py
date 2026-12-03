
from pathlib import Path
import hashlib

import pytest

from src.pdi.models import ParsedDocument
from src.pdi.parsers.base import BaseParser
from src.pdi.parsers.detector import FileFormatDetector
from src.pdi.parsers.txt_parser import TXTParser
from src.pdi.parsers.pdf_parser import PDFParser
from src.pdi.parsers.docx_parser import DOCXParser
from src.pdi.parsers.html_parser import HTMLParser
from src.pdi.parsers.registry import ParserRegistry


CORPUS = Path(__file__).resolve().parents[1] / "corpus"


@pytest.fixture(scope="session")
def registry():
    return ParserRegistry()


@pytest.fixture(scope="session")
def corpus_documents(registry):
    return registry.parse_directory(CORPUS)


# =====================================
# Document Model
# =====================================

def test_document_model():

    document = ParsedDocument(
        file_name="test.txt",
        file_path="test.txt",
        detected_format="txt"
    )

    result = document.to_dict()

    assert result["file_name"] == "test.txt"
    assert result["detected_format"] == "txt"


# =====================================
# File Hash
# =====================================

def test_file_hash():

    path = CORPUS / "doc_02.txt"

    expected = hashlib.sha256(
        path.read_bytes()
    ).hexdigest()

    actual = BaseParser.calculate_file_hash(path)

    assert actual == expected
    assert len(actual) == 64


# =====================================
# Format Detection
# =====================================

@pytest.mark.parametrize(
    "filename, expected",
    [
        ("doc_01.docx", "docx"),
        ("doc_02.txt", "txt"),
        ("doc_03.xls", "html"),
        ("doc_04.pdf", "pdf"),
    ]
)
def test_format_detection(filename, expected):

    assert FileFormatDetector.detect(
        CORPUS / filename
    ) == expected


def test_empty_file_detection(tmp_path):

    path = tmp_path / "empty.txt"
    path.write_bytes(b"")

    assert FileFormatDetector.detect(path) == "empty"


def test_missing_file_detection(tmp_path):

    with pytest.raises(FileNotFoundError):

        FileFormatDetector.detect(
            tmp_path / "missing.txt"
        )


# =====================================
# TXT Parser
# =====================================

@pytest.mark.parametrize(
    "filename",
    [
        "doc_02.txt",
        "doc_05.txt",
        "doc_07.txt",
        "doc_10.txt",
        "doc_11.txt",
        "doc_18.txt",
        "doc_19.txt",
        "doc_20.txt",
    ]
)
def test_txt_documents(filename):

    document = TXTParser().parse(
        CORPUS / filename
    )

    assert document.status == "success"
    assert document.raw_text
    assert document.text_blocks

    assert document.raw_text == (
        CORPUS / filename
    ).read_bytes().decode("utf-8")

    for block in document.text_blocks:

        start = block.location.start_offset
        end = block.location.end_offset

        assert start is not None
        assert end is not None

        assert document.raw_text[start:end] == block.text


def test_persian_unicode_preservation(tmp_path):

    path = tmp_path / "persian.txt"

    original = (
        "شرکت نمونه\r\n"
        "علي رضايي\n"
        "سرمایه‌گذاری ۱۲۳۴۵"
    )

    path.write_bytes(
        original.encode("utf-8")
    )

    document = TXTParser().parse(path)

    assert document.raw_text == original


def test_invalid_utf8(tmp_path):

    path = tmp_path / "invalid.txt"
    path.write_bytes(b"\xff\xfe\xff")

    document = TXTParser().parse(path)

    assert document.status == "failed"
    assert document.errors


# =====================================
# PDF Parser
# =====================================

def test_pdf_document():

    document = PDFParser().parse(
        CORPUS / "doc_16.pdf"
    )

    assert document.status == "success"
    assert document.page_count == 1
    assert document.raw_text

    for block in document.text_blocks:

        assert block.location.page == 1
        assert block.location.bbox is not None


def test_multipage_pdf():

    document = PDFParser().parse(
        CORPUS / "doc_15.pdf"
    )

    assert document.page_count == 2
    assert document.raw_text

    pages = {
        block.location.page
        for block in document.text_blocks
    }

    assert pages == {1, 2}


def test_pdf_without_text():

    document = PDFParser().parse(
        CORPUS / "doc_08.pdf"
    )

    assert document.status == "partial"
    assert document.metadata["ocr_required"] is True
    assert document.metadata["ocr_applied"] is False
    assert document.warnings


def test_invalid_pdf(tmp_path):

    path = tmp_path / "invalid.pdf"
    path.write_bytes(b"%PDF-invalid")

    document = PDFParser().parse(path)

    assert document.status == "failed"
    assert document.errors


# =====================================
# DOCX Parser
# =====================================

def test_docx_document():

    document = DOCXParser().parse(
        CORPUS / "doc_01.docx"
    )

    assert document.status == "success"
    assert document.raw_text
    assert document.tables


def test_docx_textboxes():

    document = DOCXParser().parse(
        CORPUS / "doc_01.docx"
    )

    textboxes = [
        block.text
        for block in document.text_blocks
        if block.block_type == "textbox"
    ]

    assert len(textboxes) == 3

    assert any(
        "29/11/1403" in text
        for text in textboxes
    )


def test_docx_table_provenance():

    document = DOCXParser().parse(
        CORPUS / "doc_01.docx"
    )

    for table in document.tables:

        for cell in table.cells:

            assert cell.location.table is not None
            assert cell.location.row is not None
            assert cell.location.column is not None


# =====================================
# HTML Parser
# =====================================

def test_html_disguised_as_xls():

    document = HTMLParser().parse(
        CORPUS / "doc_03.xls"
    )

    assert document.status == "success"
    assert document.detected_format == "html"
    assert document.metadata["extension_mismatch"] is True
    assert document.raw_text


def test_html_tables():

    document = HTMLParser().parse(
        CORPUS / "doc_03.xls"
    )

    assert len(document.tables) == 13

    total_cells = sum(
        len(table.cells)
        for table in document.tables
    )

    assert total_cells == 859


def test_html_merged_cells():

    document = HTMLParser().parse(
        CORPUS / "doc_03.xls"
    )

    merged_cells = [
        cell
        for table in document.tables
        for cell in table.cells
        if cell.row_span > 1 or cell.column_span > 1
    ]

    assert len(merged_cells) == 70


# =====================================
# Parser Registry
# =====================================

def test_supported_formats(registry):

    assert registry.supported_formats() == [
        "docx",
        "html",
        "pdf",
        "txt"
    ]


def test_automatic_parser_selection(registry):

    document = registry.parse(
        CORPUS / "doc_03.xls"
    )

    assert document.metadata["parser_name"] == "HTMLParser"


def test_missing_file_handling(registry, tmp_path):

    document = registry.parse(
        tmp_path / "missing.txt"
    )

    assert document.status == "failed"
    assert document.errors


def test_unsupported_format(registry, tmp_path):

    path = tmp_path / "unsupported.bin"
    path.write_bytes(b"\x00\xff\x00\xff")

    document = registry.parse(path)

    assert document.status == "failed"
    assert document.errors


# =====================================
# Full Corpus Integration
# =====================================

def test_corpus_document_count(corpus_documents):

    assert len(corpus_documents) == 20


def test_corpus_processing_status(corpus_documents):

    successful = [
        document
        for document in corpus_documents
        if document.status == "success"
    ]

    partial = [
        document
        for document in corpus_documents
        if document.status == "partial"
    ]

    failed = [
        document
        for document in corpus_documents
        if document.status == "failed"
    ]

    assert len(successful) == 19
    assert len(partial) == 1
    assert len(failed) == 0


def test_corpus_provenance(corpus_documents):

    for document in corpus_documents:

        for block in document.text_blocks:

            assert (
                block.location.file_name
                == document.file_name
            )

        for table in document.tables:

            for cell in table.cells:

                assert (
                    cell.location.file_name
                    == document.file_name
                )


def test_corpus_file_hashes(corpus_documents):

    for document in corpus_documents:

        assert len(document.file_hash) == 64

        expected = hashlib.sha256(
            Path(document.file_path).read_bytes()
        ).hexdigest()

        assert document.file_hash == expected

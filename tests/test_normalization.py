
import pytest

from src.pdi.preprocessing.persian import PersianNormalizer


@pytest.mark.parametrize(
    "original, expected",
    [
        ("علي رضايي", "علی رضایی"),
        ("شركت", "شرکت"),
        ("سرمايه‌گذاري", "سرمایه گذاری"),
        ("۱۴۰۳/۰۵/۱۳", "1403/05/13"),
        ("٢٥٠٠٠", "25000"),
        ("ﻣﺪﻳﺮﻋﺎﻣﻞ", "مدیرعامل"),
        ("25،000،000", "25,000,000"),
        ("ھﯿﺌﺖ", "هیئت"),
        ("ہ", "ه"),
        ("  شرکت   نمونه  ", "شرکت نمونه"),
        ("شـرکت", "شرکت"),
        ("", ""),
        ("   ", ""),
        ("شرکت\r\nنمونه", "شرکت نمونه"),
        ("۱۲۳٬۴۵۶٫۷۸", "123,456.78"),
        ("\ufeffشرکت", "شرکت"),
    ]
)
def test_normalization(original, expected):

    result = PersianNormalizer.normalize(original)

    assert result.text == expected
    assert result.original == original

    assert len(result.text) == len(result.offsets)


def test_original_span_recovery():

    result = PersianNormalizer.normalize(
        "شركت  علي رضايي"
    )

    start = result.text.index("علی")
    end = len(result.text)

    assert result.original_span(
        start,
        end
    ) == (6, 15)

    assert result.original_text(
        start,
        end
    ) == "علي رضايي"


def test_digit_provenance():

    result = PersianNormalizer.normalize(
        "تاریخ: ۱۴۰۳/۰۵/۱۳"
    )

    start = result.text.index("1403")
    end = len(result.text)

    assert result.original_text(
        start,
        end
    ) == "۱۴۰۳/۰۵/۱۳"


def test_whitespace_mapping():

    result = PersianNormalizer.normalize(
        "شرکت   نمونه"
    )

    position = result.text.index(" ")

    assert result.original_text(
        position,
        position + 1
    ) == "   "


def test_unicode_expansion_mapping():

    result = PersianNormalizer.normalize("ﻻ")

    assert result.text == "لا"

    assert result.offsets == (
        (0, 1),
        (0, 1)
    )

    assert result.original_text(
        0,
        2
    ) == "ﻻ"


def test_original_text_preservation():

    original = "شركت\u200cنمونه ۱۲۳"

    result = PersianNormalizer.normalize(original)

    assert result.original == original


def test_invalid_span():

    result = PersianNormalizer.normalize("شرکت")

    with pytest.raises(ValueError):

        result.original_span(-1, 2)

    with pytest.raises(ValueError):

        result.original_span(0, 100)

    with pytest.raises(ValueError):

        result.original_span(2, 2)


def test_offsets_are_ordered():

    result = PersianNormalizer.normalize(
        "  شركت  سرمايه‌گذاري ۱۴۰۳ "
    )

    previous_start = -1

    for start, end in result.offsets:

        assert 0 <= start < end <= len(result.original)

        assert start >= previous_start

        previous_start = start


def test_normalization_idempotency():

    original = "شركت  سرمايه‌گذاري ۱۴۰۳"

    first = PersianNormalizer.normalize(
        original
    ).text

    second = PersianNormalizer.normalize(
        first
    ).text

    assert first == second


def test_empty_text_mapping():

    result = PersianNormalizer.normalize("")

    assert result.text == ""
    assert result.offsets == ()


def test_boundary_whitespace_mapping():

    result = PersianNormalizer.normalize(
        "  شرکت  "
    )

    assert result.text == "شرکت"

    assert result.original_span(
        0,
        len(result.text)
    ) == (2, 6)


def test_removed_character_mapping():

    result = PersianNormalizer.normalize(
        "شـرکت"
    )

    assert result.text == "شرکت"

    assert result.original_text(
        0,
        len(result.text)
    ) == "شـرکت"


def test_persian_number_mapping():

    result = PersianNormalizer.normalize(
        "مبلغ: ۲۵٬۰۰۰٬۰۰۰ ریال"
    )

    start = result.text.index("25")
    end = start + len("25,000,000")

    assert result.original_text(
        start,
        end
    ) == "۲۵٬۰۰۰٬۰۰۰"

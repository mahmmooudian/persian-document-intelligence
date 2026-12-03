
import re


class ExtractionPatterns:
    """Regular expressions for Persian information extraction."""

    # Dates: YYYY/MM/DD, DD/MM/YYYY, YY/MM/DD
    DATE = re.compile(
        r"(?<![0-9/])"
        r"(?:"
        r"(?:13|14)[0-9]{2}\s*[/.-]\s*"
        r"[0-9]{1,2}\s*[/.-]\s*[0-9]{1,2}"
        r"|"
        r"[0-9]{1,2}\s*[/.-]\s*"
        r"[0-9]{1,2}\s*[/.-]\s*(?:13|14)[0-9]{2}"
        r"|"
        r"[0-9]{2}\s*/\s*[0-9]{1,2}\s*/\s*[0-9]{1,2}"
        r")"
        r"(?![0-9/])"
    )

    NUMBER = (
        r"(?:[0-9]{1,3}(?:,[0-9]{3})+|[0-9]+)"
        r"(?:\.[0-9]+)?"
    )

    # Financial values with explicit monetary units.
    AMOUNT = re.compile(
        rf"(?<![0-9,.])"
        rf"{NUMBER}"
        r"\s*"
        r"(?:(?:هزار\s+میلیارد|هزار|میلیون|میلیارد|تریلیون)\s*)?"
        r"(?:ریال|تومان|دلار|یورو)"
        r"(?![\u0621-\u064a\u067e\u0686\u0698\u06af\u06cc])"
    )

    # Corporate national identifier: 11 digits.
    NATIONAL_ID = re.compile(
        r"(?<![0-9])"
        r"(?:شناسه\s*ملی|ش\s*\.?\s*م\.?)"
        r"\s*[:=]?\s*"
        r"(?P<value>[0-9]{11})"
        r"(?![0-9])"
    )

    # Personal national code: 10 digits.
    NATIONAL_CODE = re.compile(
        r"(?<![0-9])"
        r"(?:کد\s*ملی|شماره\s*ملی|ک\s*\.?\s*م\.?)"
        r"\s*[:=]?\s*"
        r"(?P<value>[0-9]{10})"
        r"(?![0-9])"
    )

    REGISTRATION_NUMBER = re.compile(
        r"(?:شماره\s*ثبت|ثبت\s*شماره)"
        r"\s*[:=]?\s*"
        r"(?P<value>[0-9]+)"
    )

    PERCENTAGE = re.compile(
        rf"(?<![0-9,.])"
        rf"{NUMBER}"
        r"\s*(?:درصد|%|٪)"
    )

    SHARE_COUNT = re.compile(
        rf"(?<![0-9,.])"
        rf"{NUMBER}"
        r"\s*"
        r"(?:(?:هزار|میلیون|میلیارد)\s*)?"
        r"(?:سهم|سهام)"
    )

    ROLE = re.compile(
        r"رئیس\s*(?:هیئت|هیات)\s*مدیره"
        r"|رییس\s*(?:هیئت|هیات)\s*مدیره"
        r"|نایب\s*رئیس\s*(?:هیئت|هیات)\s*مدیره"
        r"|نایب\s*رییس\s*(?:هیئت|هیات)\s*مدیره"
        r"|مدیر\s*عامل"
        r"|عضو\s*(?:هیئت|هیات)\s*مدیره"
        r"|بازرس\s*اصلی"
        r"|بازرس\s*علی\s*البدل"
        r"|حسابرس\s*مستقل"
        r"|نماینده"
        r"|ضامن"
        r"|متعهد\s*پذیره\s*نویسی"
        r"|بازارگردان"
    )

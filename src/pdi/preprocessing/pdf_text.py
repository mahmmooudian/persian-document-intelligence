
import re

from .persian import PersianNormalizer


class PDFTextInterpreter:
    """
    Interpret visually reversed Persian PDF text.

    This class does not modify the original extracted evidence.
    """

    HEADER_MARKERS = (
        "کد ملی",
        "شناسه ملی",
        "نام مدیرعامل",
        "نام نماینده",
        "نام عضو",
        "تعداد سهام",
        "اسامی سهامداران",
        "درصد",
        "میلیون ریال",
        "مبلغ",
        "ارزش اسمی",
        "رشته تحصیلی",
        "مقطع تحصیلی",
        "هیئت مدیره",
        "هیات مدیره",
        "تئیه",
    )

    @classmethod
    def reverse_visual_text(cls, text: str) -> str:
        """Recover candidate reading order from visual RTL text."""

        lines = []

        for raw_line in text.splitlines():

            normalized = PersianNormalizer.normalize(
                raw_line
            ).text

            if not normalized:
                continue

            tokens = normalized.split()

            corrected = []

            for token in reversed(tokens):

                # Do not reverse numbers or numeric separators.
                if re.fullmatch(
                    r"[0-9.,/%+-]+",
                    token
                ):
                    corrected.append(token)
                    continue

                # Reverse purely Persian/Arabic letter tokens.
                if re.fullmatch(
                    r"[\u0600-\u06ff]+",
                    token
                ):
                    corrected.append(token[::-1])
                else:
                    corrected.append(token)

            lines.append(" ".join(corrected))

        return " ".join(lines)

    @classmethod
    def header_score(cls, text: str) -> int:

        return sum(
            marker in text
            for marker in cls.HEADER_MARKERS
            if marker != "تئیه"
        )

    @classmethod
    def detect_reversed_headers(
        cls,
        headers: list[str]
    ) -> bool:
        """Detect reversal using recognizable header vocabulary."""

        normal_score = 0
        reversed_score = 0

        for header in headers:

            normal = PersianNormalizer.normalize(
                header
            ).text

            reversed_text = cls.reverse_visual_text(
                header
            )

            normal_score += cls.header_score(normal)
            reversed_score += cls.header_score(
                reversed_text
            )

        return reversed_score > normal_score

    @classmethod
    def interpret(
        cls,
        text: str,
        reversed_order: bool = False
    ) -> str:

        if reversed_order:
            return cls.reverse_visual_text(text)

        return PersianNormalizer.normalize(text).text

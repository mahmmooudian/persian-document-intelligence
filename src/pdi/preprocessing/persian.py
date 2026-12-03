
from dataclasses import dataclass
import unicodedata


@dataclass(frozen=True)
class NormalizedText:
    """Normalized text with a mapping to original source spans."""

    original: str
    text: str
    offsets: tuple[tuple[int, int], ...]

    def original_span(
        self,
        start: int,
        end: int
    ) -> tuple[int, int]:
        """Map a normalized span back to the original text."""

        if not 0 <= start < end <= len(self.text):
            raise ValueError("Invalid normalized text span.")

        return (
            self.offsets[start][0],
            self.offsets[end - 1][1]
        )

    def original_text(
        self,
        start: int,
        end: int
    ) -> str:
        """Retrieve the original substring for a normalized span."""

        original_start, original_end = self.original_span(
            start,
            end
        )

        return self.original[
            original_start:original_end
        ]


class PersianNormalizer:
    """Normalize Persian text while retaining source provenance."""

    CHARACTER_MAP = str.maketrans({

        # Arabic and Persian character variants
        "ي": "ی",
        "ى": "ی",
        "ك": "ک",
        "ھ": "ه",
        "ہ": "ه",

        # Persian digits
        "۰": "0",
        "۱": "1",
        "۲": "2",
        "۳": "3",
        "۴": "4",
        "۵": "5",
        "۶": "6",
        "۷": "7",
        "۸": "8",
        "۹": "9",

        # Arabic digits
        "٠": "0",
        "١": "1",
        "٢": "2",
        "٣": "3",
        "٤": "4",
        "٥": "5",
        "٦": "6",
        "٧": "7",
        "٨": "8",
        "٩": "9",

        # Numeric separators and punctuation
        "،": ",",
        "٬": ",",
        "٫": ".",

        # Whitespace characters
        "\u200c": " ",
        "\u00a0": " ",
    })

    REMOVABLE_CHARACTERS = {

        # Arabic elongation character
        "\u0640",

        # Zero-width characters
        "\u200b",
        "\u200d",

        # Directional marks
        "\u200e",
        "\u200f",
        "\u061c",

        # Bidirectional formatting characters
        "\u202a",
        "\u202b",
        "\u202c",
        "\u202d",
        "\u202e",

        # Unicode directional isolates
        "\u2066",
        "\u2067",
        "\u2068",
        "\u2069",

        # Byte order mark
        "\ufeff",
    }

    @classmethod
    def normalize(
        cls,
        original: str
    ) -> NormalizedText:
        """
        Normalize Persian text without modifying the original source.

        Each normalized character retains a reference to its
        corresponding character span in the original text.
        """

        characters: list[str] = []
        offsets: list[tuple[int, int]] = []

        for index, source_character in enumerate(original):

            # Expand Unicode compatibility and presentation forms.
            expanded = unicodedata.normalize(
                "NFKC",
                source_character
            )

            for character in expanded:

                translated = character.translate(
                    cls.CHARACTER_MAP
                )

                for value in translated:

                    # Remove formatting characters.
                    if value in cls.REMOVABLE_CHARACTERS:
                        continue

                    # Remove non-spacing combining marks.
                    if unicodedata.category(value) == "Mn":
                        continue

                    # Normalize whitespace.
                    if value.isspace():

                        if characters and characters[-1] == " ":

                            previous_start = offsets[-1][0]

                            offsets[-1] = (
                                previous_start,
                                index + 1
                            )

                            continue

                        value = " "

                    characters.append(value)

                    offsets.append(
                        (index, index + 1)
                    )

        # Identify leading and trailing whitespace boundaries.
        left = 0
        right = len(characters)

        while left < right and characters[left] == " ":
            left += 1

        while right > left and characters[right - 1] == " ":
            right -= 1

        normalized_characters = characters[left:right]
        normalized_offsets = offsets[left:right]

        return NormalizedText(
            original=original,
            text="".join(normalized_characters),
            offsets=tuple(normalized_offsets)
        )

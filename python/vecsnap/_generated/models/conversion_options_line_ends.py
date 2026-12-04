from typing import Literal

ConversionOptionsLineEnds = Literal["flat", "round"]

CONVERSION_OPTIONS_LINE_ENDS_VALUES: set[ConversionOptionsLineEnds] = {
    "flat",
    "round",
}


def check_conversion_options_line_ends(value: str) -> ConversionOptionsLineEnds:
    if value in CONVERSION_OPTIONS_LINE_ENDS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONVERSION_OPTIONS_LINE_ENDS_VALUES!r}"
    )

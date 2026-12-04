from typing import Literal

CreateConversionBodyOptionsLineEnds = Literal["flat", "round"]

CREATE_CONVERSION_BODY_OPTIONS_LINE_ENDS_VALUES: set[
    CreateConversionBodyOptionsLineEnds
] = {
    "flat",
    "round",
}


def check_create_conversion_body_options_line_ends(
    value: str,
) -> CreateConversionBodyOptionsLineEnds:
    if value in CREATE_CONVERSION_BODY_OPTIONS_LINE_ENDS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_CONVERSION_BODY_OPTIONS_LINE_ENDS_VALUES!r}"
    )

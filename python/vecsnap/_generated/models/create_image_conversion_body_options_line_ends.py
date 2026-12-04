from typing import Literal

CreateImageConversionBodyOptionsLineEnds = Literal["flat", "round"]

CREATE_IMAGE_CONVERSION_BODY_OPTIONS_LINE_ENDS_VALUES: set[
    CreateImageConversionBodyOptionsLineEnds
] = {
    "flat",
    "round",
}


def check_create_image_conversion_body_options_line_ends(
    value: str,
) -> CreateImageConversionBodyOptionsLineEnds:
    if value in CREATE_IMAGE_CONVERSION_BODY_OPTIONS_LINE_ENDS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_IMAGE_CONVERSION_BODY_OPTIONS_LINE_ENDS_VALUES!r}"
    )

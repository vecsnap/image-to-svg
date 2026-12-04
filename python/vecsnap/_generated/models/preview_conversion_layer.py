from typing import Literal

PreviewConversionLayer = Literal["cut", "outline", "plot"]

PREVIEW_CONVERSION_LAYER_VALUES: set[PreviewConversionLayer] = {
    "cut",
    "outline",
    "plot",
}


def check_preview_conversion_layer(value: str) -> PreviewConversionLayer:
    if value in PREVIEW_CONVERSION_LAYER_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PREVIEW_CONVERSION_LAYER_VALUES!r}"
    )

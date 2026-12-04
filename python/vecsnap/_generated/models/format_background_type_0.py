from typing import Literal

FormatBackgroundType0 = Literal["dropped", "kept"]

FORMAT_BACKGROUND_TYPE_0_VALUES: set[FormatBackgroundType0] = {
    "dropped",
    "kept",
}


def check_format_background_type_0(value: str) -> FormatBackgroundType0:
    if value in FORMAT_BACKGROUND_TYPE_0_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {FORMAT_BACKGROUND_TYPE_0_VALUES!r}"
    )

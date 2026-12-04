from typing import Literal

CreateConversionBodyPreset = Literal["centerline", "default"]

CREATE_CONVERSION_BODY_PRESET_VALUES: set[CreateConversionBodyPreset] = {
    "centerline",
    "default",
}


def check_create_conversion_body_preset(value: str) -> CreateConversionBodyPreset:
    if value in CREATE_CONVERSION_BODY_PRESET_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_CONVERSION_BODY_PRESET_VALUES!r}"
    )

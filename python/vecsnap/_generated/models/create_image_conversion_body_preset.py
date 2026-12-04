from typing import Literal

CreateImageConversionBodyPreset = Literal["centerline", "default"]

CREATE_IMAGE_CONVERSION_BODY_PRESET_VALUES: set[CreateImageConversionBodyPreset] = {
    "centerline",
    "default",
}


def check_create_image_conversion_body_preset(
    value: str,
) -> CreateImageConversionBodyPreset:
    if value in CREATE_IMAGE_CONVERSION_BODY_PRESET_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_IMAGE_CONVERSION_BODY_PRESET_VALUES!r}"
    )

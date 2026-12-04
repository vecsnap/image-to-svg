from typing import Literal

VectorizeJsonBodyPreset = Literal["centerline", "default"]

VECTORIZE_JSON_BODY_PRESET_VALUES: set[VectorizeJsonBodyPreset] = {
    "centerline",
    "default",
}


def check_vectorize_json_body_preset(value: str) -> VectorizeJsonBodyPreset:
    if value in VECTORIZE_JSON_BODY_PRESET_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {VECTORIZE_JSON_BODY_PRESET_VALUES!r}"
    )

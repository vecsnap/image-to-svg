from typing import Literal

VectorizeFilesBodyPreset = Literal["centerline", "default"]

VECTORIZE_FILES_BODY_PRESET_VALUES: set[VectorizeFilesBodyPreset] = {
    "centerline",
    "default",
}


def check_vectorize_files_body_preset(value: str) -> VectorizeFilesBodyPreset:
    if value in VECTORIZE_FILES_BODY_PRESET_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {VECTORIZE_FILES_BODY_PRESET_VALUES!r}"
    )

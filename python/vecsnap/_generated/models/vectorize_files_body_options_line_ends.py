from typing import Literal

VectorizeFilesBodyOptionsLineEnds = Literal["flat", "round"]

VECTORIZE_FILES_BODY_OPTIONS_LINE_ENDS_VALUES: set[
    VectorizeFilesBodyOptionsLineEnds
] = {
    "flat",
    "round",
}


def check_vectorize_files_body_options_line_ends(
    value: str,
) -> VectorizeFilesBodyOptionsLineEnds:
    if value in VECTORIZE_FILES_BODY_OPTIONS_LINE_ENDS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {VECTORIZE_FILES_BODY_OPTIONS_LINE_ENDS_VALUES!r}"
    )

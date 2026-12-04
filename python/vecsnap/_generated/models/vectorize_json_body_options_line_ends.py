from typing import Literal

VectorizeJsonBodyOptionsLineEnds = Literal["flat", "round"]

VECTORIZE_JSON_BODY_OPTIONS_LINE_ENDS_VALUES: set[VectorizeJsonBodyOptionsLineEnds] = {
    "flat",
    "round",
}


def check_vectorize_json_body_options_line_ends(
    value: str,
) -> VectorizeJsonBodyOptionsLineEnds:
    if value in VECTORIZE_JSON_BODY_OPTIONS_LINE_ENDS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {VECTORIZE_JSON_BODY_OPTIONS_LINE_ENDS_VALUES!r}"
    )

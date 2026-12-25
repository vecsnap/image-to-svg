from typing import Literal

PutConversionFeedbackBodyReasonsItem = Literal[
    "background",
    "failed",
    "lost_detail",
    "rough_edges",
    "text",
    "thin_lines",
    "too_many_shapes",
    "wrong_colors",
]

PUT_CONVERSION_FEEDBACK_BODY_REASONS_ITEM_VALUES: set[
    PutConversionFeedbackBodyReasonsItem
] = {
    "background",
    "failed",
    "lost_detail",
    "rough_edges",
    "text",
    "thin_lines",
    "too_many_shapes",
    "wrong_colors",
}


def check_put_conversion_feedback_body_reasons_item(
    value: str,
) -> PutConversionFeedbackBodyReasonsItem:
    if value in PUT_CONVERSION_FEEDBACK_BODY_REASONS_ITEM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PUT_CONVERSION_FEEDBACK_BODY_REASONS_ITEM_VALUES!r}"
    )

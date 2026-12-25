from typing import Literal

PutConversionFeedbackResponse200VerdictNamedItem = Literal[
    "background",
    "failed",
    "lost_detail",
    "rough_edges",
    "text",
    "thin_lines",
    "too_many_shapes",
    "wrong_colors",
]

PUT_CONVERSION_FEEDBACK_RESPONSE_200_VERDICT_NAMED_ITEM_VALUES: set[
    PutConversionFeedbackResponse200VerdictNamedItem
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


def check_put_conversion_feedback_response_200_verdict_named_item(
    value: str,
) -> PutConversionFeedbackResponse200VerdictNamedItem:
    if value in PUT_CONVERSION_FEEDBACK_RESPONSE_200_VERDICT_NAMED_ITEM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PUT_CONVERSION_FEEDBACK_RESPONSE_200_VERDICT_NAMED_ITEM_VALUES!r}"
    )

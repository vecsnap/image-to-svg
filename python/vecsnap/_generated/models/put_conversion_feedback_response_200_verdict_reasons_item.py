from typing import Literal

PutConversionFeedbackResponse200VerdictReasonsItem = Literal[
    "failed", "lost_detail", "rough_edges", "text", "too_many_shapes", "wrong_colors"
]

PUT_CONVERSION_FEEDBACK_RESPONSE_200_VERDICT_REASONS_ITEM_VALUES: set[
    PutConversionFeedbackResponse200VerdictReasonsItem
] = {
    "failed",
    "lost_detail",
    "rough_edges",
    "text",
    "too_many_shapes",
    "wrong_colors",
}


def check_put_conversion_feedback_response_200_verdict_reasons_item(
    value: str,
) -> PutConversionFeedbackResponse200VerdictReasonsItem:
    if value in PUT_CONVERSION_FEEDBACK_RESPONSE_200_VERDICT_REASONS_ITEM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PUT_CONVERSION_FEEDBACK_RESPONSE_200_VERDICT_REASONS_ITEM_VALUES!r}"
    )

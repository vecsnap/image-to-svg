from typing import Literal

GetConversionFeedbackResponse200VerdictType0ReasonsItem = Literal[
    "failed", "lost_detail", "rough_edges", "text", "too_many_shapes", "wrong_colors"
]

GET_CONVERSION_FEEDBACK_RESPONSE_200_VERDICT_TYPE_0_REASONS_ITEM_VALUES: set[
    GetConversionFeedbackResponse200VerdictType0ReasonsItem
] = {
    "failed",
    "lost_detail",
    "rough_edges",
    "text",
    "too_many_shapes",
    "wrong_colors",
}


def check_get_conversion_feedback_response_200_verdict_type_0_reasons_item(
    value: str,
) -> GetConversionFeedbackResponse200VerdictType0ReasonsItem:
    if value in GET_CONVERSION_FEEDBACK_RESPONSE_200_VERDICT_TYPE_0_REASONS_ITEM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_CONVERSION_FEEDBACK_RESPONSE_200_VERDICT_TYPE_0_REASONS_ITEM_VALUES!r}"
    )

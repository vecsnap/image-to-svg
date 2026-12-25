from typing import Literal

GetConversionFeedbackResponse200VerdictType0NamedItem = Literal[
    "background",
    "failed",
    "lost_detail",
    "rough_edges",
    "text",
    "thin_lines",
    "too_many_shapes",
    "wrong_colors",
]

GET_CONVERSION_FEEDBACK_RESPONSE_200_VERDICT_TYPE_0_NAMED_ITEM_VALUES: set[
    GetConversionFeedbackResponse200VerdictType0NamedItem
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


def check_get_conversion_feedback_response_200_verdict_type_0_named_item(
    value: str,
) -> GetConversionFeedbackResponse200VerdictType0NamedItem:
    if value in GET_CONVERSION_FEEDBACK_RESPONSE_200_VERDICT_TYPE_0_NAMED_ITEM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_CONVERSION_FEEDBACK_RESPONSE_200_VERDICT_TYPE_0_NAMED_ITEM_VALUES!r}"
    )

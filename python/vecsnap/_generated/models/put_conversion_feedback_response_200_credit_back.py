from typing import Literal

PutConversionFeedbackResponse200CreditBack = Literal[
    "already", "given", "limit", "none"
]

PUT_CONVERSION_FEEDBACK_RESPONSE_200_CREDIT_BACK_VALUES: set[
    PutConversionFeedbackResponse200CreditBack
] = {
    "already",
    "given",
    "limit",
    "none",
}


def check_put_conversion_feedback_response_200_credit_back(
    value: str,
) -> PutConversionFeedbackResponse200CreditBack:
    if value in PUT_CONVERSION_FEEDBACK_RESPONSE_200_CREDIT_BACK_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PUT_CONVERSION_FEEDBACK_RESPONSE_200_CREDIT_BACK_VALUES!r}"
    )

from typing import Literal

GetConversionFeedbackResponse200VerdictType0Vote = Literal["down", "up"]

GET_CONVERSION_FEEDBACK_RESPONSE_200_VERDICT_TYPE_0_VOTE_VALUES: set[
    GetConversionFeedbackResponse200VerdictType0Vote
] = {
    "down",
    "up",
}


def check_get_conversion_feedback_response_200_verdict_type_0_vote(
    value: str,
) -> GetConversionFeedbackResponse200VerdictType0Vote:
    if value in GET_CONVERSION_FEEDBACK_RESPONSE_200_VERDICT_TYPE_0_VOTE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_CONVERSION_FEEDBACK_RESPONSE_200_VERDICT_TYPE_0_VOTE_VALUES!r}"
    )

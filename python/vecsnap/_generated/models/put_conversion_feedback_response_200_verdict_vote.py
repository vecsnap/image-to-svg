from typing import Literal

PutConversionFeedbackResponse200VerdictVote = Literal["down", "up"]

PUT_CONVERSION_FEEDBACK_RESPONSE_200_VERDICT_VOTE_VALUES: set[
    PutConversionFeedbackResponse200VerdictVote
] = {
    "down",
    "up",
}


def check_put_conversion_feedback_response_200_verdict_vote(
    value: str,
) -> PutConversionFeedbackResponse200VerdictVote:
    if value in PUT_CONVERSION_FEEDBACK_RESPONSE_200_VERDICT_VOTE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PUT_CONVERSION_FEEDBACK_RESPONSE_200_VERDICT_VOTE_VALUES!r}"
    )

from typing import Literal

PutConversionFeedbackBodyVote = Literal["down", "up"]

PUT_CONVERSION_FEEDBACK_BODY_VOTE_VALUES: set[PutConversionFeedbackBodyVote] = {
    "down",
    "up",
}


def check_put_conversion_feedback_body_vote(
    value: str,
) -> PutConversionFeedbackBodyVote:
    if value in PUT_CONVERSION_FEEDBACK_BODY_VOTE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PUT_CONVERSION_FEEDBACK_BODY_VOTE_VALUES!r}"
    )

from typing import Literal

RestoreImagesResponse200OutcomesItemOutcome = Literal[
    "in_library", "not_found", "restored"
]

RESTORE_IMAGES_RESPONSE_200_OUTCOMES_ITEM_OUTCOME_VALUES: set[
    RestoreImagesResponse200OutcomesItemOutcome
] = {
    "in_library",
    "not_found",
    "restored",
}


def check_restore_images_response_200_outcomes_item_outcome(
    value: str,
) -> RestoreImagesResponse200OutcomesItemOutcome:
    if value in RESTORE_IMAGES_RESPONSE_200_OUTCOMES_ITEM_OUTCOME_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {RESTORE_IMAGES_RESPONSE_200_OUTCOMES_ITEM_OUTCOME_VALUES!r}"
    )

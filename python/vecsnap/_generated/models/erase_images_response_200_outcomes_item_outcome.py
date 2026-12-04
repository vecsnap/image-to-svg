from typing import Literal

EraseImagesResponse200OutcomesItemOutcome = Literal[
    "erased", "not_deleted", "not_found"
]

ERASE_IMAGES_RESPONSE_200_OUTCOMES_ITEM_OUTCOME_VALUES: set[
    EraseImagesResponse200OutcomesItemOutcome
] = {
    "erased",
    "not_deleted",
    "not_found",
}


def check_erase_images_response_200_outcomes_item_outcome(
    value: str,
) -> EraseImagesResponse200OutcomesItemOutcome:
    if value in ERASE_IMAGES_RESPONSE_200_OUTCOMES_ITEM_OUTCOME_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ERASE_IMAGES_RESPONSE_200_OUTCOMES_ITEM_OUTCOME_VALUES!r}"
    )

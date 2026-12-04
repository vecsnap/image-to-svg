from typing import Literal

DeleteImagesResponse200OutcomesItemOutcome = Literal[
    "already_deleted", "converting", "deleted", "not_found"
]

DELETE_IMAGES_RESPONSE_200_OUTCOMES_ITEM_OUTCOME_VALUES: set[
    DeleteImagesResponse200OutcomesItemOutcome
] = {
    "already_deleted",
    "converting",
    "deleted",
    "not_found",
}


def check_delete_images_response_200_outcomes_item_outcome(
    value: str,
) -> DeleteImagesResponse200OutcomesItemOutcome:
    if value in DELETE_IMAGES_RESPONSE_200_OUTCOMES_ITEM_OUTCOME_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DELETE_IMAGES_RESPONSE_200_OUTCOMES_ITEM_OUTCOME_VALUES!r}"
    )

from typing import Literal

ImageDetailState = Literal["converting", "failed", "ready"]

IMAGE_DETAIL_STATE_VALUES: set[ImageDetailState] = {
    "converting",
    "failed",
    "ready",
}


def check_image_detail_state(value: str) -> ImageDetailState:
    if value in IMAGE_DETAIL_STATE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {IMAGE_DETAIL_STATE_VALUES!r}"
    )

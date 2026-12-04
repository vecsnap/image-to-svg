from typing import Literal

ImageState = Literal["converting", "failed", "ready"]

IMAGE_STATE_VALUES: set[ImageState] = {
    "converting",
    "failed",
    "ready",
}


def check_image_state(value: str) -> ImageState:
    if value in IMAGE_STATE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {IMAGE_STATE_VALUES!r}"
    )

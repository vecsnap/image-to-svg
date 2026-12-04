from typing import Literal

ImageVersionStatus = Literal[
    "canceled", "completed", "expired", "failed", "processing", "queued", "waiting"
]

IMAGE_VERSION_STATUS_VALUES: set[ImageVersionStatus] = {
    "canceled",
    "completed",
    "expired",
    "failed",
    "processing",
    "queued",
    "waiting",
}


def check_image_version_status(value: str) -> ImageVersionStatus:
    if value in IMAGE_VERSION_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {IMAGE_VERSION_STATUS_VALUES!r}"
    )

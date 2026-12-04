from typing import Literal

ImageVersionAllowance = Literal["credit", "own", "shared"]

IMAGE_VERSION_ALLOWANCE_VALUES: set[ImageVersionAllowance] = {
    "credit",
    "own",
    "shared",
}


def check_image_version_allowance(value: str) -> ImageVersionAllowance:
    if value in IMAGE_VERSION_ALLOWANCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {IMAGE_VERSION_ALLOWANCE_VALUES!r}"
    )

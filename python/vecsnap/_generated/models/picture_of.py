from typing import Literal

PictureOf = Literal["result", "upload"]

PICTURE_OF_VALUES: set[PictureOf] = {
    "result",
    "upload",
}


def check_picture_of(value: str) -> PictureOf:
    if value in PICTURE_OF_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PICTURE_OF_VALUES!r}"
    )

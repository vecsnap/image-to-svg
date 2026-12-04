from typing import Literal

ListImagesDeleted = Literal["false", "true"]

LIST_IMAGES_DELETED_VALUES: set[ListImagesDeleted] = {
    "false",
    "true",
}


def check_list_images_deleted(value: str) -> ListImagesDeleted:
    if value in LIST_IMAGES_DELETED_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_IMAGES_DELETED_VALUES!r}"
    )

from typing import Literal

ListImagesFilter = Literal["all", "failed", "not_downloaded", "unlocked"]

LIST_IMAGES_FILTER_VALUES: set[ListImagesFilter] = {
    "all",
    "failed",
    "not_downloaded",
    "unlocked",
}


def check_list_images_filter(value: str) -> ListImagesFilter:
    if value in LIST_IMAGES_FILTER_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_IMAGES_FILTER_VALUES!r}"
    )

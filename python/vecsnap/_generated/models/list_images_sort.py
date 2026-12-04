from typing import Literal

ListImagesSort = Literal["name", "newest", "oldest"]

LIST_IMAGES_SORT_VALUES: set[ListImagesSort] = {
    "name",
    "newest",
    "oldest",
}


def check_list_images_sort(value: str) -> ListImagesSort:
    if value in LIST_IMAGES_SORT_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_IMAGES_SORT_VALUES!r}"
    )

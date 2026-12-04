from typing import Literal

DeleteConversionResponse200Deleted = Literal["conversion", "image"]

DELETE_CONVERSION_RESPONSE_200_DELETED_VALUES: set[
    DeleteConversionResponse200Deleted
] = {
    "conversion",
    "image",
}


def check_delete_conversion_response_200_deleted(
    value: str,
) -> DeleteConversionResponse200Deleted:
    if value in DELETE_CONVERSION_RESPONSE_200_DELETED_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DELETE_CONVERSION_RESPONSE_200_DELETED_VALUES!r}"
    )

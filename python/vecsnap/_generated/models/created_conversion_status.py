from typing import Literal

CreatedConversionStatus = Literal[
    "canceled", "completed", "expired", "failed", "processing", "queued", "waiting"
]

CREATED_CONVERSION_STATUS_VALUES: set[CreatedConversionStatus] = {
    "canceled",
    "completed",
    "expired",
    "failed",
    "processing",
    "queued",
    "waiting",
}


def check_created_conversion_status(value: str) -> CreatedConversionStatus:
    if value in CREATED_CONVERSION_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATED_CONVERSION_STATUS_VALUES!r}"
    )

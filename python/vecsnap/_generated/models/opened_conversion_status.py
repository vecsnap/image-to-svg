from typing import Literal

OpenedConversionStatus = Literal[
    "canceled", "completed", "expired", "failed", "processing", "queued", "waiting"
]

OPENED_CONVERSION_STATUS_VALUES: set[OpenedConversionStatus] = {
    "canceled",
    "completed",
    "expired",
    "failed",
    "processing",
    "queued",
    "waiting",
}


def check_opened_conversion_status(value: str) -> OpenedConversionStatus:
    if value in OPENED_CONVERSION_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {OPENED_CONVERSION_STATUS_VALUES!r}"
    )

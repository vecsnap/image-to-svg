from typing import Literal

ConversionStatus = Literal[
    "canceled", "completed", "expired", "failed", "processing", "queued", "waiting"
]

CONVERSION_STATUS_VALUES: set[ConversionStatus] = {
    "canceled",
    "completed",
    "expired",
    "failed",
    "processing",
    "queued",
    "waiting",
}


def check_conversion_status(value: str) -> ConversionStatus:
    if value in CONVERSION_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONVERSION_STATUS_VALUES!r}"
    )

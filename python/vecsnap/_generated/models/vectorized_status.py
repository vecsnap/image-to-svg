from typing import Literal

VectorizedStatus = Literal[
    "canceled", "completed", "expired", "failed", "processing", "queued", "waiting"
]

VECTORIZED_STATUS_VALUES: set[VectorizedStatus] = {
    "canceled",
    "completed",
    "expired",
    "failed",
    "processing",
    "queued",
    "waiting",
}


def check_vectorized_status(value: str) -> VectorizedStatus:
    if value in VECTORIZED_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {VECTORIZED_STATUS_VALUES!r}"
    )

from typing import Literal

VectorizedAllowance = Literal["credit", "own", "shared"]

VECTORIZED_ALLOWANCE_VALUES: set[VectorizedAllowance] = {
    "credit",
    "own",
    "shared",
}


def check_vectorized_allowance(value: str) -> VectorizedAllowance:
    if value in VECTORIZED_ALLOWANCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {VECTORIZED_ALLOWANCE_VALUES!r}"
    )

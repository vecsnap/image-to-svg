from typing import Literal

CreatedConversionAllowance = Literal["credit", "own", "shared"]

CREATED_CONVERSION_ALLOWANCE_VALUES: set[CreatedConversionAllowance] = {
    "credit",
    "own",
    "shared",
}


def check_created_conversion_allowance(value: str) -> CreatedConversionAllowance:
    if value in CREATED_CONVERSION_ALLOWANCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATED_CONVERSION_ALLOWANCE_VALUES!r}"
    )

from typing import Literal

ConversionAllowance = Literal["credit", "own", "shared"]

CONVERSION_ALLOWANCE_VALUES: set[ConversionAllowance] = {
    "credit",
    "own",
    "shared",
}


def check_conversion_allowance(value: str) -> ConversionAllowance:
    if value in CONVERSION_ALLOWANCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONVERSION_ALLOWANCE_VALUES!r}"
    )

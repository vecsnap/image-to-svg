from typing import Literal

OpenedConversionAllowance = Literal["credit", "own", "shared"]

OPENED_CONVERSION_ALLOWANCE_VALUES: set[OpenedConversionAllowance] = {
    "credit",
    "own",
    "shared",
}


def check_opened_conversion_allowance(value: str) -> OpenedConversionAllowance:
    if value in OPENED_CONVERSION_ALLOWANCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {OPENED_CONVERSION_ALLOWANCE_VALUES!r}"
    )

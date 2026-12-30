from typing import Literal

GetConversionSizeOf = Literal["lines", "look"]

GET_CONVERSION_SIZE_OF_VALUES: set[GetConversionSizeOf] = {
    "lines",
    "look",
}


def check_get_conversion_size_of(value: str) -> GetConversionSizeOf:
    if value in GET_CONVERSION_SIZE_OF_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_CONVERSION_SIZE_OF_VALUES!r}"
    )

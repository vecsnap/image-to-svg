from typing import Literal

DownloadConversionUnits = Literal["in", "mm"]

DOWNLOAD_CONVERSION_UNITS_VALUES: set[DownloadConversionUnits] = {
    "in",
    "mm",
}


def check_download_conversion_units(value: str) -> DownloadConversionUnits:
    if value in DOWNLOAD_CONVERSION_UNITS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DOWNLOAD_CONVERSION_UNITS_VALUES!r}"
    )

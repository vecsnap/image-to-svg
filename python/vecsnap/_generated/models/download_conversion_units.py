from typing import Literal

DownloadConversionUnits = Literal["cm", "ft", "in", "m", "mm"]

DOWNLOAD_CONVERSION_UNITS_VALUES: set[DownloadConversionUnits] = {
    "cm",
    "ft",
    "in",
    "m",
    "mm",
}


def check_download_conversion_units(value: str) -> DownloadConversionUnits:
    if value in DOWNLOAD_CONVERSION_UNITS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DOWNLOAD_CONVERSION_UNITS_VALUES!r}"
    )

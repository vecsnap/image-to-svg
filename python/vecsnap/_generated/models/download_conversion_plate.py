from typing import Literal

DownloadConversionPlate = Literal["outline", "rectangle"]

DOWNLOAD_CONVERSION_PLATE_VALUES: set[DownloadConversionPlate] = {
    "outline",
    "rectangle",
}


def check_download_conversion_plate(value: str) -> DownloadConversionPlate:
    if value in DOWNLOAD_CONVERSION_PLATE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DOWNLOAD_CONVERSION_PLATE_VALUES!r}"
    )

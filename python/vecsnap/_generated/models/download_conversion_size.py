from typing import Literal

DownloadConversionSize = Literal["2048", "4096", "8192"]

DOWNLOAD_CONVERSION_SIZE_VALUES: set[DownloadConversionSize] = {
    "2048",
    "4096",
    "8192",
}


def check_download_conversion_size(value: str) -> DownloadConversionSize:
    if value in DOWNLOAD_CONVERSION_SIZE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DOWNLOAD_CONVERSION_SIZE_VALUES!r}"
    )

from typing import Literal

DownloadConversionFile = Literal["dxf", "pdf", "svg"]

DOWNLOAD_CONVERSION_FILE_VALUES: set[DownloadConversionFile] = {
    "dxf",
    "pdf",
    "svg",
}


def check_download_conversion_file(value: str) -> DownloadConversionFile:
    if value in DOWNLOAD_CONVERSION_FILE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DOWNLOAD_CONVERSION_FILE_VALUES!r}"
    )

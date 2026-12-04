from typing import Literal

DownloadConversionRetrace = Literal["false", "true"]

DOWNLOAD_CONVERSION_RETRACE_VALUES: set[DownloadConversionRetrace] = {
    "false",
    "true",
}


def check_download_conversion_retrace(value: str) -> DownloadConversionRetrace:
    if value in DOWNLOAD_CONVERSION_RETRACE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DOWNLOAD_CONVERSION_RETRACE_VALUES!r}"
    )

from typing import Literal

DownloadConversionAs = Literal[
    "3mf",
    "ai",
    "cad",
    "cut",
    "cut-line",
    "dxf",
    "eps",
    "layers",
    "pdf",
    "plot",
    "plot-dxf",
    "png",
    "stencil",
    "stl",
    "svg",
]

DOWNLOAD_CONVERSION_AS_VALUES: set[DownloadConversionAs] = {
    "3mf",
    "ai",
    "cad",
    "cut",
    "cut-line",
    "dxf",
    "eps",
    "layers",
    "pdf",
    "plot",
    "plot-dxf",
    "png",
    "stencil",
    "stl",
    "svg",
}


def check_download_conversion_as(value: str) -> DownloadConversionAs:
    if value in DOWNLOAD_CONVERSION_AS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DOWNLOAD_CONVERSION_AS_VALUES!r}"
    )

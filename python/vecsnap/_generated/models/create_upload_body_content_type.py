from typing import Literal

CreateUploadBodyContentType = Literal[
    "application/illustrator",
    "application/pdf",
    "application/postscript",
    "application/vnd.adobe.illustrator",
    "application/x-pdf",
    "image/apng",
    "image/avif",
    "image/bmp",
    "image/gif",
    "image/jpeg",
    "image/jpg",
    "image/pjpeg",
    "image/png",
    "image/svg+xml",
    "image/tif",
    "image/tiff",
    "image/webp",
    "image/x-bmp",
    "image/x-ms-bmp",
    "image/x-tiff",
]

CREATE_UPLOAD_BODY_CONTENT_TYPE_VALUES: set[CreateUploadBodyContentType] = {
    "application/illustrator",
    "application/pdf",
    "application/postscript",
    "application/vnd.adobe.illustrator",
    "application/x-pdf",
    "image/apng",
    "image/avif",
    "image/bmp",
    "image/gif",
    "image/jpeg",
    "image/jpg",
    "image/pjpeg",
    "image/png",
    "image/svg+xml",
    "image/tif",
    "image/tiff",
    "image/webp",
    "image/x-bmp",
    "image/x-ms-bmp",
    "image/x-tiff",
}


def check_create_upload_body_content_type(value: str) -> CreateUploadBodyContentType:
    if value in CREATE_UPLOAD_BODY_CONTENT_TYPE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_UPLOAD_BODY_CONTENT_TYPE_VALUES!r}"
    )

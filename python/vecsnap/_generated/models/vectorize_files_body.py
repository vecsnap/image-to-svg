from __future__ import annotations

import json
from collections.abc import Mapping
from io import BytesIO
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from .. import types
from ..models.vectorize_files_body_preset import (
    VectorizeFilesBodyPreset,
    check_vectorize_files_body_preset,
)
from ..types import UNSET, File, FileTypes, Unset

if TYPE_CHECKING:
    from ..models.vectorize_files_body_options import VectorizeFilesBodyOptions


T = TypeVar("T", bound="VectorizeFilesBody")


@_attrs_define
class VectorizeFilesBody:
    """
    Attributes:
        url (str | Unset): An https link to the image: we fetch it, up to 10 MB in 10 seconds, public addresses only, at
            most 3 redirects.
        input_key (str | Unset): An upload you already made (POST /uploads), for files up to 10 MB.
        wait (int | Unset): Seconds to hold the request open for the result. 0 answers at once (202): use it with a
            webhook. Default: 30.
        unlock (bool | Unset): Default `true`: the conversion unlocks its image. `false` converts and spends nothing:
            the answer holds the figures and no files, and `POST /conversions/{id}/unlock` takes the file later. A connected
            app's pass never unlocks here: for it the default is `false`, and `true` is 403 `pass_not_allowed` (the person
            unlocks).
        preset (VectorizeFilesBodyPreset | Unset):  Default: 'default'.
        options (VectorizeFilesBodyOptions | Unset): Optional choices about this image beside its preset. `{}` for none.
            Two conversions share a cached result only with the same options. Not offered yet: `merge` (a redraw that merges
            two colors is not offered yet; merge them in the Colors tab, or ask for fewer colors).
        filename (str | Unset): OPTIONAL: the image's name, kept as its label and the download's name. Default: the
            file's or the URL's own.
        file (File | Unset): The image itself: PNG, JPG, WebP, AVIF, GIF, BMP, TIFF, SVG or PDF. Larger files go through
            an upload (POST /uploads, then `inputKey`). At most 4 MB.
    """

    url: str | Unset = UNSET
    input_key: str | Unset = UNSET
    wait: int | Unset = 30
    unlock: bool | Unset = UNSET
    preset: VectorizeFilesBodyPreset | Unset = "default"
    options: VectorizeFilesBodyOptions | Unset = UNSET
    filename: str | Unset = UNSET
    file: File | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        input_key = self.input_key

        wait = self.wait

        unlock = self.unlock

        preset: str | Unset = UNSET
        if not isinstance(self.preset, Unset):
            preset = self.preset

        options: dict[str, Any] | Unset = UNSET
        if not isinstance(self.options, Unset):
            options = self.options.to_dict()

        filename = self.filename

        file: FileTypes | Unset = UNSET
        if not isinstance(self.file, Unset):
            file = self.file.to_tuple()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if url is not UNSET:
            field_dict["url"] = url
        if input_key is not UNSET:
            field_dict["inputKey"] = input_key
        if wait is not UNSET:
            field_dict["wait"] = wait
        if unlock is not UNSET:
            field_dict["unlock"] = unlock
        if preset is not UNSET:
            field_dict["preset"] = preset
        if options is not UNSET:
            field_dict["options"] = options
        if filename is not UNSET:
            field_dict["filename"] = filename
        if file is not UNSET:
            field_dict["file"] = file

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.url, Unset):
            files.append(("url", (None, str(self.url).encode(), "text/plain")))

        if not isinstance(self.input_key, Unset):
            files.append(
                ("inputKey", (None, str(self.input_key).encode(), "text/plain"))
            )

        if not isinstance(self.wait, Unset):
            files.append(("wait", (None, str(self.wait).encode(), "text/plain")))

        if not isinstance(self.unlock, Unset):
            files.append(("unlock", (None, str(self.unlock).encode(), "text/plain")))

        if not isinstance(self.preset, Unset):
            files.append(("preset", (None, str(self.preset).encode(), "text/plain")))

        if not isinstance(self.options, Unset):
            files.append(
                (
                    "options",
                    (
                        None,
                        json.dumps(self.options.to_dict()).encode(),
                        "application/json",
                    ),
                )
            )

        if not isinstance(self.filename, Unset):
            files.append(
                ("filename", (None, str(self.filename).encode(), "text/plain"))
            )

        if not isinstance(self.file, Unset):
            files.append(("file", self.file.to_tuple()))

        return files

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.vectorize_files_body_options import (
            VectorizeFilesBodyOptions,
        )

        d = dict(src_dict)
        url = d.pop("url", UNSET)

        input_key = d.pop("inputKey", UNSET)

        wait = d.pop("wait", UNSET)

        unlock = d.pop("unlock", UNSET)

        _preset = d.pop("preset", UNSET)
        preset: VectorizeFilesBodyPreset | Unset
        if isinstance(_preset, Unset):
            preset = UNSET
        else:
            preset = check_vectorize_files_body_preset(_preset)

        _options = d.pop("options", UNSET)
        options: VectorizeFilesBodyOptions | Unset
        if isinstance(_options, Unset):
            options = UNSET
        else:
            options = VectorizeFilesBodyOptions.from_dict(_options)

        filename = d.pop("filename", UNSET)

        _file = d.pop("file", UNSET)
        file: File | Unset
        if isinstance(_file, Unset):
            file = UNSET
        else:
            file = File(payload=BytesIO(_file))

        vectorize_files_body = cls(
            url=url,
            input_key=input_key,
            wait=wait,
            unlock=unlock,
            preset=preset,
            options=options,
            filename=filename,
            file=file,
        )

        return vectorize_files_body

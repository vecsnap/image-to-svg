from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.vectorize_json_body_preset import (
    VectorizeJsonBodyPreset,
    check_vectorize_json_body_preset,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.vectorize_json_body_options import VectorizeJsonBodyOptions


T = TypeVar("T", bound="VectorizeJsonBody")


@_attrs_define
class VectorizeJsonBody:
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
        preset (VectorizeJsonBodyPreset | Unset):  Default: 'default'.
        options (VectorizeJsonBodyOptions | Unset): Optional choices about this image beside its preset. `{}` for none.
            Two conversions share a cached result only with the same options. Not offered yet: `merge` (a redraw that merges
            two colors is not offered yet; merge them in the Colors tab, or ask for fewer colors).
        filename (str | Unset): OPTIONAL: the image's name, kept as its label and the download's name. Default: the
            file's or the URL's own.
    """

    url: str | Unset = UNSET
    input_key: str | Unset = UNSET
    wait: int | Unset = 30
    unlock: bool | Unset = UNSET
    preset: VectorizeJsonBodyPreset | Unset = "default"
    options: VectorizeJsonBodyOptions | Unset = UNSET
    filename: str | Unset = UNSET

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

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.vectorize_json_body_options import (
            VectorizeJsonBodyOptions,
        )

        d = dict(src_dict)
        url = d.pop("url", UNSET)

        input_key = d.pop("inputKey", UNSET)

        wait = d.pop("wait", UNSET)

        unlock = d.pop("unlock", UNSET)

        _preset = d.pop("preset", UNSET)
        preset: VectorizeJsonBodyPreset | Unset
        if isinstance(_preset, Unset):
            preset = UNSET
        else:
            preset = check_vectorize_json_body_preset(_preset)

        _options = d.pop("options", UNSET)
        options: VectorizeJsonBodyOptions | Unset
        if isinstance(_options, Unset):
            options = UNSET
        else:
            options = VectorizeJsonBodyOptions.from_dict(_options)

        filename = d.pop("filename", UNSET)

        vectorize_json_body = cls(
            url=url,
            input_key=input_key,
            wait=wait,
            unlock=unlock,
            preset=preset,
            options=options,
            filename=filename,
        )

        return vectorize_json_body

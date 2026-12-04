from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.create_conversion_body_preset import (
    CreateConversionBodyPreset,
    check_create_conversion_body_preset,
)
from ..models.create_conversion_body_tool import (
    CreateConversionBodyTool,
    check_create_conversion_body_tool,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_conversion_body_clean_options import (
        CreateConversionBodyCleanOptions,
    )
    from ..models.create_conversion_body_crop import CreateConversionBodyCrop
    from ..models.create_conversion_body_options import CreateConversionBodyOptions


T = TypeVar("T", bound="CreateConversionBody")


@_attrs_define
class CreateConversionBody:
    """
    Attributes:
        input_key (str): From POST /uploads. Must be the caller's.
        idempotency_key (str): Unique per conversion you mean: a retry with the same key is answered with the conversion
            it made.
        input_hash (str | Unset): OPTIONAL assertion about what was uploaded. The API computes the real hash itself and
            answers `input_hash_mismatch` on disagreement: a client-chosen cache key would be a cache-poisoning path.
        preset (CreateConversionBodyPreset | Unset):  Default: 'default'.
        options (CreateConversionBodyOptions | Unset): Optional choices about this image beside its preset. `{}` for
            none. Two conversions share a cached result only with the same options. Not offered yet: `merge` (a redraw that
            merges two colors is not offered yet; merge them in the Colors tab, or ask for fewer colors).
        tool (CreateConversionBodyTool | Unset): What a conversion does. `redraw` (the default): the engine draws the
            picture again, any image, an SVG's picture too; it may unlock its image (a credit). `clean`: an SVG upload kept
            within a distance you choose, its named steps each a setting (`cleanOptions`). A Clean takes no preset and never
            an unlock: its files are free. Default: 'redraw'.
        clean_options (CreateConversionBodyCleanOptions | Unset): A Clean's settings (`tool: clean`), each the engine's
            step: `{}` for the defaults. Two Cleans share a cached result only with the same settings.
        crop (CreateConversionBodyCrop | Unset): OPTIONAL: draw only this part of the upload: a new image, with its own
            unlock. Not of an SVG.
        page (int | Unset): OPTIONAL, a PDF's only: the page to draw, counted from 1 (default 1). A later page is a new
            image, with its own unlock. GET /uploads/pages says how many pages the upload has; a page past its last fails
            the conversion, refunded.
        filename (str | Unset): OPTIONAL: the uploaded file's own name. Kept as a cleaned label (the base name, no
            extension, at most 80 characters); the download is `<name>.svg`.
        unlock (bool | Unset): OPTIONAL: unlock the image with this conversion: 1 credit held now, committed when it
            completes, refunded if it fails. On an image already unlocked it holds nothing (a free re-run); on one a
            conversion still running is unlocking, 409 `unlock_pending`. No request spends a credit unless it says so.
            Default: False.
        queue (bool | Unset): OPTIONAL: past the active limit, WAIT in line (status `waiting`) instead of a 409
            `too_many_active_jobs`. It starts by itself when one of the caller's conversions ends, oldest first, and may be
            stopped while it waits (POST /conversions/{id}/cancel). Every cap applies at creation: a waiting conversion
            counts against the day, and a held credit is held while it waits. Default: False.
    """

    input_key: str
    idempotency_key: str
    input_hash: str | Unset = UNSET
    preset: CreateConversionBodyPreset | Unset = "default"
    options: CreateConversionBodyOptions | Unset = UNSET
    tool: CreateConversionBodyTool | Unset = "redraw"
    clean_options: CreateConversionBodyCleanOptions | Unset = UNSET
    crop: CreateConversionBodyCrop | Unset = UNSET
    page: int | Unset = UNSET
    filename: str | Unset = UNSET
    unlock: bool | Unset = False
    queue: bool | Unset = False

    def to_dict(self) -> dict[str, Any]:
        input_key = self.input_key

        idempotency_key = self.idempotency_key

        input_hash = self.input_hash

        preset: str | Unset = UNSET
        if not isinstance(self.preset, Unset):
            preset = self.preset

        options: dict[str, Any] | Unset = UNSET
        if not isinstance(self.options, Unset):
            options = self.options.to_dict()

        tool: str | Unset = UNSET
        if not isinstance(self.tool, Unset):
            tool = self.tool

        clean_options: dict[str, Any] | Unset = UNSET
        if not isinstance(self.clean_options, Unset):
            clean_options = self.clean_options.to_dict()

        crop: dict[str, Any] | Unset = UNSET
        if not isinstance(self.crop, Unset):
            crop = self.crop.to_dict()

        page = self.page

        filename = self.filename

        unlock = self.unlock

        queue = self.queue

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "inputKey": input_key,
                "idempotencyKey": idempotency_key,
            }
        )
        if input_hash is not UNSET:
            field_dict["inputHash"] = input_hash
        if preset is not UNSET:
            field_dict["preset"] = preset
        if options is not UNSET:
            field_dict["options"] = options
        if tool is not UNSET:
            field_dict["tool"] = tool
        if clean_options is not UNSET:
            field_dict["cleanOptions"] = clean_options
        if crop is not UNSET:
            field_dict["crop"] = crop
        if page is not UNSET:
            field_dict["page"] = page
        if filename is not UNSET:
            field_dict["filename"] = filename
        if unlock is not UNSET:
            field_dict["unlock"] = unlock
        if queue is not UNSET:
            field_dict["queue"] = queue

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.create_conversion_body_clean_options import (
            CreateConversionBodyCleanOptions,
        )
        from ..models.create_conversion_body_crop import (
            CreateConversionBodyCrop,
        )
        from ..models.create_conversion_body_options import (
            CreateConversionBodyOptions,
        )

        d = dict(src_dict)
        input_key = d.pop("inputKey")

        idempotency_key = d.pop("idempotencyKey")

        input_hash = d.pop("inputHash", UNSET)

        _preset = d.pop("preset", UNSET)
        preset: CreateConversionBodyPreset | Unset
        if isinstance(_preset, Unset):
            preset = UNSET
        else:
            preset = check_create_conversion_body_preset(_preset)

        _options = d.pop("options", UNSET)
        options: CreateConversionBodyOptions | Unset
        if isinstance(_options, Unset):
            options = UNSET
        else:
            options = CreateConversionBodyOptions.from_dict(_options)

        _tool = d.pop("tool", UNSET)
        tool: CreateConversionBodyTool | Unset
        if isinstance(_tool, Unset):
            tool = UNSET
        else:
            tool = check_create_conversion_body_tool(_tool)

        _clean_options = d.pop("cleanOptions", UNSET)
        clean_options: CreateConversionBodyCleanOptions | Unset
        if isinstance(_clean_options, Unset):
            clean_options = UNSET
        else:
            clean_options = CreateConversionBodyCleanOptions.from_dict(_clean_options)

        _crop = d.pop("crop", UNSET)
        crop: CreateConversionBodyCrop | Unset
        if isinstance(_crop, Unset):
            crop = UNSET
        else:
            crop = CreateConversionBodyCrop.from_dict(_crop)

        page = d.pop("page", UNSET)

        filename = d.pop("filename", UNSET)

        unlock = d.pop("unlock", UNSET)

        queue = d.pop("queue", UNSET)

        create_conversion_body = cls(
            input_key=input_key,
            idempotency_key=idempotency_key,
            input_hash=input_hash,
            preset=preset,
            options=options,
            tool=tool,
            clean_options=clean_options,
            crop=crop,
            page=page,
            filename=filename,
            unlock=unlock,
            queue=queue,
        )

        return create_conversion_body

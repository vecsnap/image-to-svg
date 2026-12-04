from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.create_image_conversion_body_preset import (
    CreateImageConversionBodyPreset,
    check_create_image_conversion_body_preset,
)
from ..models.create_image_conversion_body_tool import (
    CreateImageConversionBodyTool,
    check_create_image_conversion_body_tool,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_image_conversion_body_clean_options import (
        CreateImageConversionBodyCleanOptions,
    )
    from ..models.create_image_conversion_body_crop import CreateImageConversionBodyCrop
    from ..models.create_image_conversion_body_crop_shown import (
        CreateImageConversionBodyCropShown,
    )
    from ..models.create_image_conversion_body_options import (
        CreateImageConversionBodyOptions,
    )


T = TypeVar("T", bound="CreateImageConversionBody")


@_attrs_define
class CreateImageConversionBody:
    """
    Attributes:
        idempotency_key (str):
        preset (CreateImageConversionBodyPreset | Unset):  Default: 'default'.
        crop (CreateImageConversionBodyCrop | Unset): OPTIONAL: draw only this part of the image as shown: a NEW image,
            with its own unlock, never a version of this one.
        crop_shown (CreateImageConversionBodyCropShown | Unset): OPTIONAL, with `crop`: the size of the picture the box
            was drawn on, when `GET /conversions/{id}/original` gave a smaller one.
        options (CreateImageConversionBodyOptions | Unset): Optional choices about this image beside its preset. `{}`
            for none. Two conversions share a cached result only with the same options. Not offered yet: `merge` (a redraw
            that merges two colors is not offered yet; merge them in the Colors tab, or ask for fewer colors).
        tool (CreateImageConversionBodyTool | Unset): What a conversion does. `redraw` (the default): the engine draws
            the picture again, any image, an SVG's picture too; it may unlock its image (a credit). `clean`: an SVG upload
            kept within a distance you choose, its named steps each a setting (`cleanOptions`). A Clean takes no preset and
            never an unlock: its files are free.
        clean_options (CreateImageConversionBodyCleanOptions | Unset): A Clean's settings (`tool: clean`), each the
            engine's step: `{}` for the defaults. Two Cleans share a cached result only with the same settings.
    """

    idempotency_key: str
    preset: CreateImageConversionBodyPreset | Unset = "default"
    crop: CreateImageConversionBodyCrop | Unset = UNSET
    crop_shown: CreateImageConversionBodyCropShown | Unset = UNSET
    options: CreateImageConversionBodyOptions | Unset = UNSET
    tool: CreateImageConversionBodyTool | Unset = UNSET
    clean_options: CreateImageConversionBodyCleanOptions | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        idempotency_key = self.idempotency_key

        preset: str | Unset = UNSET
        if not isinstance(self.preset, Unset):
            preset = self.preset

        crop: dict[str, Any] | Unset = UNSET
        if not isinstance(self.crop, Unset):
            crop = self.crop.to_dict()

        crop_shown: dict[str, Any] | Unset = UNSET
        if not isinstance(self.crop_shown, Unset):
            crop_shown = self.crop_shown.to_dict()

        options: dict[str, Any] | Unset = UNSET
        if not isinstance(self.options, Unset):
            options = self.options.to_dict()

        tool: str | Unset = UNSET
        if not isinstance(self.tool, Unset):
            tool = self.tool

        clean_options: dict[str, Any] | Unset = UNSET
        if not isinstance(self.clean_options, Unset):
            clean_options = self.clean_options.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "idempotencyKey": idempotency_key,
            }
        )
        if preset is not UNSET:
            field_dict["preset"] = preset
        if crop is not UNSET:
            field_dict["crop"] = crop
        if crop_shown is not UNSET:
            field_dict["cropShown"] = crop_shown
        if options is not UNSET:
            field_dict["options"] = options
        if tool is not UNSET:
            field_dict["tool"] = tool
        if clean_options is not UNSET:
            field_dict["cleanOptions"] = clean_options

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.create_image_conversion_body_clean_options import (
            CreateImageConversionBodyCleanOptions,
        )
        from ..models.create_image_conversion_body_crop import (
            CreateImageConversionBodyCrop,
        )
        from ..models.create_image_conversion_body_crop_shown import (
            CreateImageConversionBodyCropShown,
        )
        from ..models.create_image_conversion_body_options import (
            CreateImageConversionBodyOptions,
        )

        d = dict(src_dict)
        idempotency_key = d.pop("idempotencyKey")

        _preset = d.pop("preset", UNSET)
        preset: CreateImageConversionBodyPreset | Unset
        if isinstance(_preset, Unset):
            preset = UNSET
        else:
            preset = check_create_image_conversion_body_preset(_preset)

        _crop = d.pop("crop", UNSET)
        crop: CreateImageConversionBodyCrop | Unset
        if isinstance(_crop, Unset):
            crop = UNSET
        else:
            crop = CreateImageConversionBodyCrop.from_dict(_crop)

        _crop_shown = d.pop("cropShown", UNSET)
        crop_shown: CreateImageConversionBodyCropShown | Unset
        if isinstance(_crop_shown, Unset):
            crop_shown = UNSET
        else:
            crop_shown = CreateImageConversionBodyCropShown.from_dict(_crop_shown)

        _options = d.pop("options", UNSET)
        options: CreateImageConversionBodyOptions | Unset
        if isinstance(_options, Unset):
            options = UNSET
        else:
            options = CreateImageConversionBodyOptions.from_dict(_options)

        _tool = d.pop("tool", UNSET)
        tool: CreateImageConversionBodyTool | Unset
        if isinstance(_tool, Unset):
            tool = UNSET
        else:
            tool = check_create_image_conversion_body_tool(_tool)

        _clean_options = d.pop("cleanOptions", UNSET)
        clean_options: CreateImageConversionBodyCleanOptions | Unset
        if isinstance(_clean_options, Unset):
            clean_options = UNSET
        else:
            clean_options = CreateImageConversionBodyCleanOptions.from_dict(
                _clean_options
            )

        create_image_conversion_body = cls(
            idempotency_key=idempotency_key,
            preset=preset,
            crop=crop,
            crop_shown=crop_shown,
            options=options,
            tool=tool,
            clean_options=clean_options,
        )

        return create_image_conversion_body

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.image_version_allowance import (
    ImageVersionAllowance,
    check_image_version_allowance,
)
from ..models.image_version_status import ImageVersionStatus, check_image_version_status
from ..models.tool import Tool, check_tool

if TYPE_CHECKING:
    from ..models.clean_options import CleanOptions
    from ..models.conversion_options import ConversionOptions
    from ..models.conversion_result import ConversionResult
    from ..models.crop import Crop
    from ..models.failure import Failure
    from ..models.image_version_original_size_type_0 import (
        ImageVersionOriginalSizeType0,
    )
    from ..models.picture import Picture


T = TypeVar("T", bound="ImageVersion")


@_attrs_define
class ImageVersion:
    """One version of an opened image: the conversion, and its own picture.

    Attributes:
        object_ (Literal['conversion']):
        id (UUID):
        livemode (bool): False for a test key's conversion, which ran on a sample and spent nothing.
        status (ImageVersionStatus): `waiting` (in line behind your running ones), `queued`, `processing`, then
            `completed`, `failed`, `expired` (it outlived its time and was ended), or `canceled` (stopped while waiting).
        phase (None | str): What a running conversion is doing now: the latest phase it reported, in order prepare,
            segment, paint, trace, fit, text, shapes, finish, compare (`compare`: a second version is drawn to compare). An
            OPEN set: show your own words for the ones you know. Never a percentage: nobody can say how long is left.
        tool (Tool): What a conversion does. `redraw` (the default): the engine draws the picture again, any image, an
            SVG's picture too; it may unlock its image (a credit). `clean`: an SVG upload kept within a distance you choose,
            its named steps each a setting (`cleanOptions`). A Clean takes no preset and never an unlock: its files are
            free.
        crop (Crop | None): The part of the upload drawn, or null for all of it.
        page (int | None): The page of a PDF drawn, counted from 1; null for an upload that is no PDF.
        preset (str): The preset a Redraw was made with. A Clean has none and reads `clean` here: `tool` says what it
            does.
        options (ConversionOptions): Optional choices about this image beside its preset. `{}` for none. Two conversions
            share a cached result only with the same options. Not offered yet: `merge` (a redraw that merges two colors is
            not offered yet; merge them in the Colors tab, or ask for fewer colors).
        clean_options (CleanOptions | None): A Clean's settings as asked (only those that differ from the defaults);
            null for a Redraw.
        image_id (None | UUID): Its image in the library: every conversion of the same bytes is a version of one image.
        filename (None | str): The uploaded file's name, cleaned: the files download as `<filename>.svg`
            (`<filename>-<format>.svg` for every other format). Null if none was sent.
        input_format (None | str): The format the uploaded bytes proved to be (png, jpeg, webp, avif, gif, bmp, tiff,
            svg, pdf, an OPEN set). Every conversion of one image is the same bytes, so one format. Null only for an upload
            the API did not mint.
        original_size (ImageVersionOriginalSizeType0 | None): Its original's size in pixels, as a page shows it:
            upright, the crop's part, or its picture's own for a file no page shows as itself. Null while it runs, and on a
            conversion made before it was kept.
        unlocked (bool): Whether its image is unlocked (1 credit, once per image): every format downloads, and every re-
            run of it is free. Derived from the ledger on every read.
        allowance (ImageVersionAllowance): What it drew on: `credit` (it holds a credit to unlock its image), `own` or
            `shared` (a free conversion, counted by the daily caps).
        engine_version (str): The engine that made it. A newer one may redraw the image better: convert it again to see.
        result (ConversionResult | None): Set once it is `completed`; null before, and on every other ending.
        failure (Failure | None): Set on `failed` and `expired`; null otherwise.
        input_deleted_at (datetime.datetime | None): When the uploaded file was deleted, or null while it is kept: at
            least 7 full UTC days, then swept. Results never are.
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        picture (None | Picture): This version's own picture: its result's preview, else its upload while kept, else
            null.
    """

    object_: Literal["conversion"]
    id: UUID
    livemode: bool
    status: ImageVersionStatus
    phase: None | str
    tool: Tool
    crop: Crop | None
    page: int | None
    preset: str
    options: ConversionOptions
    clean_options: CleanOptions | None
    image_id: None | UUID
    filename: None | str
    input_format: None | str
    original_size: ImageVersionOriginalSizeType0 | None
    unlocked: bool
    allowance: ImageVersionAllowance
    engine_version: str
    result: ConversionResult | None
    failure: Failure | None
    input_deleted_at: datetime.datetime | None
    created_at: datetime.datetime
    updated_at: datetime.datetime
    picture: None | Picture
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.clean_options import CleanOptions
        from ..models.conversion_result import ConversionResult
        from ..models.crop import Crop
        from ..models.failure import Failure
        from ..models.image_version_original_size_type_0 import (
            ImageVersionOriginalSizeType0,
        )
        from ..models.picture import Picture

        object_ = self.object_

        id = str(self.id)

        livemode = self.livemode

        status: str = self.status

        phase: None | str
        phase = self.phase

        tool: str = self.tool

        crop: dict[str, Any] | None
        if isinstance(self.crop, Crop):
            crop = self.crop.to_dict()
        else:
            crop = self.crop

        page: int | None
        page = self.page

        preset = self.preset

        options = self.options.to_dict()

        clean_options: dict[str, Any] | None
        if isinstance(self.clean_options, CleanOptions):
            clean_options = self.clean_options.to_dict()
        else:
            clean_options = self.clean_options

        image_id: None | str
        if isinstance(self.image_id, UUID):
            image_id = str(self.image_id)
        else:
            image_id = self.image_id

        filename: None | str
        filename = self.filename

        input_format: None | str
        input_format = self.input_format

        original_size: dict[str, Any] | None
        if isinstance(self.original_size, ImageVersionOriginalSizeType0):
            original_size = self.original_size.to_dict()
        else:
            original_size = self.original_size

        unlocked = self.unlocked

        allowance: str = self.allowance

        engine_version = self.engine_version

        result: dict[str, Any] | None
        if isinstance(self.result, ConversionResult):
            result = self.result.to_dict()
        else:
            result = self.result

        failure: dict[str, Any] | None
        if isinstance(self.failure, Failure):
            failure = self.failure.to_dict()
        else:
            failure = self.failure

        input_deleted_at: None | str
        if isinstance(self.input_deleted_at, datetime.datetime):
            input_deleted_at = self.input_deleted_at.isoformat()
        else:
            input_deleted_at = self.input_deleted_at

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        picture: dict[str, Any] | None
        if isinstance(self.picture, Picture):
            picture = self.picture.to_dict()
        else:
            picture = self.picture

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "livemode": livemode,
                "status": status,
                "phase": phase,
                "tool": tool,
                "crop": crop,
                "page": page,
                "preset": preset,
                "options": options,
                "cleanOptions": clean_options,
                "imageId": image_id,
                "filename": filename,
                "inputFormat": input_format,
                "originalSize": original_size,
                "unlocked": unlocked,
                "allowance": allowance,
                "engineVersion": engine_version,
                "result": result,
                "failure": failure,
                "inputDeletedAt": input_deleted_at,
                "createdAt": created_at,
                "updatedAt": updated_at,
                "picture": picture,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.clean_options import CleanOptions
        from ..models.conversion_options import ConversionOptions
        from ..models.conversion_result import ConversionResult
        from ..models.crop import Crop
        from ..models.failure import Failure
        from ..models.image_version_original_size_type_0 import (
            ImageVersionOriginalSizeType0,
        )
        from ..models.picture import Picture

        d = dict(src_dict)
        object_ = cast(Literal["conversion"], d.pop("object"))
        if object_ != "conversion":
            raise ValueError(f"object must match const 'conversion', got '{object_}'")

        id = UUID(d.pop("id"))

        livemode = d.pop("livemode")

        status = check_image_version_status(d.pop("status"))

        def _parse_phase(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        phase = _parse_phase(d.pop("phase"))

        tool = check_tool(d.pop("tool"))

        def _parse_crop(data: object) -> Crop | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                crop_type_0 = Crop.from_dict(data)

                return crop_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Crop | None, data)

        crop = _parse_crop(d.pop("crop"))

        def _parse_page(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        page = _parse_page(d.pop("page"))

        preset = d.pop("preset")

        options = ConversionOptions.from_dict(d.pop("options"))

        def _parse_clean_options(data: object) -> CleanOptions | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                clean_options_type_0 = CleanOptions.from_dict(data)

                return clean_options_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CleanOptions | None, data)

        clean_options = _parse_clean_options(d.pop("cleanOptions"))

        def _parse_image_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                image_id_type_0 = UUID(data)

                return image_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        image_id = _parse_image_id(d.pop("imageId"))

        def _parse_filename(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        filename = _parse_filename(d.pop("filename"))

        def _parse_input_format(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        input_format = _parse_input_format(d.pop("inputFormat"))

        def _parse_original_size(data: object) -> ImageVersionOriginalSizeType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                original_size_type_0 = ImageVersionOriginalSizeType0.from_dict(data)

                return original_size_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ImageVersionOriginalSizeType0 | None, data)

        original_size = _parse_original_size(d.pop("originalSize"))

        unlocked = d.pop("unlocked")

        allowance = check_image_version_allowance(d.pop("allowance"))

        engine_version = d.pop("engineVersion")

        def _parse_result(data: object) -> ConversionResult | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                result_type_0 = ConversionResult.from_dict(data)

                return result_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ConversionResult | None, data)

        result = _parse_result(d.pop("result"))

        def _parse_failure(data: object) -> Failure | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                failure_type_0 = Failure.from_dict(data)

                return failure_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Failure | None, data)

        failure = _parse_failure(d.pop("failure"))

        def _parse_input_deleted_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                input_deleted_at_type_0 = datetime.datetime.fromisoformat(data)

                return input_deleted_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        input_deleted_at = _parse_input_deleted_at(d.pop("inputDeletedAt"))

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))

        def _parse_picture(data: object) -> None | Picture:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                picture_type_0 = Picture.from_dict(data)

                return picture_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Picture, data)

        picture = _parse_picture(d.pop("picture"))

        image_version = cls(
            object_=object_,
            id=id,
            livemode=livemode,
            status=status,
            phase=phase,
            tool=tool,
            crop=crop,
            page=page,
            preset=preset,
            options=options,
            clean_options=clean_options,
            image_id=image_id,
            filename=filename,
            input_format=input_format,
            original_size=original_size,
            unlocked=unlocked,
            allowance=allowance,
            engine_version=engine_version,
            result=result,
            failure=failure,
            input_deleted_at=input_deleted_at,
            created_at=created_at,
            updated_at=updated_at,
            picture=picture,
        )

        image_version.additional_properties = d
        return image_version

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties

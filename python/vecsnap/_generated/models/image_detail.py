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

from ..models.image_detail_state import ImageDetailState, check_image_detail_state

if TYPE_CHECKING:
    from ..models.conversion import Conversion
    from ..models.image_version import ImageVersion
    from ..models.picture import Picture


T = TypeVar("T", bound="ImageDetail")


@_attrs_define
class ImageDetail:
    """One image, opened: every live version, newest first.

    Attributes:
        object_ (Literal['image']):
        id (UUID):
        name (None | str): The person's name for it (PATCH), else its latest version's file name; null when it has
            neither.
        renamed (bool): Whether `name` is the person's own.
        created_at (datetime.datetime): Its first conversion.
        deleted_at (datetime.datetime | None): When it went to Recently deleted; null in the library. Restorable for 30
            days.
        erased_after (datetime.datetime | None): When an image in Recently deleted is erased for good; null in the
            library.
        last_converted_at (datetime.datetime): Its latest conversion: what the library sorts by.
        state (ImageDetailState): Its LATEST version's: `converting` (waiting, queued, processing), `ready` (completed),
            `failed` (failed, expired).
        versions (int): How many versions (conversions) it has.
        unlocked (bool): Every format of every version downloads; every re-run is free.
        latest (Conversion): A conversion: one image redrawn as SVG, and where it stands.
        picture (None | Picture): Its tile's picture: the latest result's preview (`result`), else the upload a version
            is made from while it is kept (`upload`), else null.
        original (None | Picture): Beside a drawn picture, the original it was drawn from (kept with that result); null
            when `picture` is the upload itself, or there is none. Not checked in the store: a result older than kept
            originals has none, and its URL fails.
        newer_engine (bool): Its latest version was made by an older engine than today's: converting it again shows the
            improvement.
        conversions (list[ImageVersion]): Every live version, newest first.
    """

    object_: Literal["image"]
    id: UUID
    name: None | str
    renamed: bool
    created_at: datetime.datetime
    deleted_at: datetime.datetime | None
    erased_after: datetime.datetime | None
    last_converted_at: datetime.datetime
    state: ImageDetailState
    versions: int
    unlocked: bool
    latest: Conversion
    picture: None | Picture
    original: None | Picture
    newer_engine: bool
    conversions: list[ImageVersion]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.picture import Picture

        object_ = self.object_

        id = str(self.id)

        name: None | str
        name = self.name

        renamed = self.renamed

        created_at = self.created_at.isoformat()

        deleted_at: None | str
        if isinstance(self.deleted_at, datetime.datetime):
            deleted_at = self.deleted_at.isoformat()
        else:
            deleted_at = self.deleted_at

        erased_after: None | str
        if isinstance(self.erased_after, datetime.datetime):
            erased_after = self.erased_after.isoformat()
        else:
            erased_after = self.erased_after

        last_converted_at = self.last_converted_at.isoformat()

        state: str = self.state

        versions = self.versions

        unlocked = self.unlocked

        latest = self.latest.to_dict()

        picture: dict[str, Any] | None
        if isinstance(self.picture, Picture):
            picture = self.picture.to_dict()
        else:
            picture = self.picture

        original: dict[str, Any] | None
        if isinstance(self.original, Picture):
            original = self.original.to_dict()
        else:
            original = self.original

        newer_engine = self.newer_engine

        conversions = []
        for conversions_item_data in self.conversions:
            conversions_item = conversions_item_data.to_dict()
            conversions.append(conversions_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "name": name,
                "renamed": renamed,
                "createdAt": created_at,
                "deletedAt": deleted_at,
                "erasedAfter": erased_after,
                "lastConvertedAt": last_converted_at,
                "state": state,
                "versions": versions,
                "unlocked": unlocked,
                "latest": latest,
                "picture": picture,
                "original": original,
                "newerEngine": newer_engine,
                "conversions": conversions,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.conversion import Conversion
        from ..models.image_version import ImageVersion
        from ..models.picture import Picture

        d = dict(src_dict)
        object_ = cast(Literal["image"], d.pop("object"))
        if object_ != "image":
            raise ValueError(f"object must match const 'image', got '{object_}'")

        id = UUID(d.pop("id"))

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        renamed = d.pop("renamed")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        def _parse_deleted_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                deleted_at_type_0 = datetime.datetime.fromisoformat(data)

                return deleted_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        deleted_at = _parse_deleted_at(d.pop("deletedAt"))

        def _parse_erased_after(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                erased_after_type_0 = datetime.datetime.fromisoformat(data)

                return erased_after_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        erased_after = _parse_erased_after(d.pop("erasedAfter"))

        last_converted_at = datetime.datetime.fromisoformat(d.pop("lastConvertedAt"))

        state = check_image_detail_state(d.pop("state"))

        versions = d.pop("versions")

        unlocked = d.pop("unlocked")

        latest = Conversion.from_dict(d.pop("latest"))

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

        def _parse_original(data: object) -> None | Picture:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                original_type_0 = Picture.from_dict(data)

                return original_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Picture, data)

        original = _parse_original(d.pop("original"))

        newer_engine = d.pop("newerEngine")

        conversions = []
        _conversions = d.pop("conversions")
        for conversions_item_data in _conversions:
            conversions_item = ImageVersion.from_dict(conversions_item_data)

            conversions.append(conversions_item)

        image_detail = cls(
            object_=object_,
            id=id,
            name=name,
            renamed=renamed,
            created_at=created_at,
            deleted_at=deleted_at,
            erased_after=erased_after,
            last_converted_at=last_converted_at,
            state=state,
            versions=versions,
            unlocked=unlocked,
            latest=latest,
            picture=picture,
            original=original,
            newer_engine=newer_engine,
            conversions=conversions,
        )

        image_detail.additional_properties = d
        return image_detail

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

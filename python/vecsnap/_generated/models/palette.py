from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import (
    Any,
    Literal,
    TypeVar,
    cast,
)
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="Palette")


@_attrs_define
class Palette:
    """A named set of the person's colors.

    Attributes:
        object_ (Literal['palette']):
        id (UUID):
        name (str):
        colors (list[str]): `#rrggbb`, lowercase, each once, in the order given.
        updated_at (datetime.datetime):
    """

    object_: Literal["palette"]
    id: UUID
    name: str
    colors: list[str]
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        id = str(self.id)

        name = self.name

        colors = self.colors

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "name": name,
                "colors": colors,
                "updatedAt": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        object_ = cast(Literal["palette"], d.pop("object"))
        if object_ != "palette":
            raise ValueError(f"object must match const 'palette', got '{object_}'")

        id = UUID(d.pop("id"))

        name = d.pop("name")

        colors = cast(list[str], d.pop("colors"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))

        palette = cls(
            object_=object_,
            id=id,
            name=name,
            colors=colors,
            updated_at=updated_at,
        )

        palette.additional_properties = d
        return palette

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
